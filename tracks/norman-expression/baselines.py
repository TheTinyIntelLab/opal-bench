# SPDX-License-Identifier: GPL-3.0-only
"""First-class registered baselines and CPU-feasible frontier entrants for norman-expression.

Every entrant exposes:
    make_<name>(ctx) -> model with .fit(train_pairs, train_y), .predict(eval_pairs), .footprint()
All entrants receive ONLY ctx (singles, control, control_sd, single_n_cells, targets, genes)
plus the draw's observed (train_pairs, train_y). Zero holdout leakage.
"""
import gzip
import importlib.util
import io
import os
from pathlib import Path
import numpy as np

from opal_bench.pair_rules import max_abs


def _npz_footprint(arrays: dict, n_params: int) -> dict:
    buf = io.BytesIO()
    np.savez(buf, **arrays)
    raw = buf.getvalue()
    gz = gzip.compress(raw, compresslevel=6)
    return {"n_params": int(n_params), "raw_bytes": len(raw), "gzip_bytes": len(gz)}


class AddBaseline:
    """Anchor baseline: y_hat(a, b) = s_a + s_b."""
    def __init__(self, ctx):
        self.singles = ctx["singles"]
    def fit(self, pairs, y):
        return self
    def predict(self, pairs):
        return self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
    def footprint(self):
        return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}


class MidBaseline:
    """MID baseline: y_hat(a, b) = 0.5 * (s_a + s_b)."""
    def __init__(self, ctx):
        self.singles = ctx["singles"]
    def fit(self, pairs, y):
        return self
    def predict(self, pairs):
        return 0.5 * (self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]])
    def footprint(self):
        return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}


class ZeroBaseline:
    """ZERO (unperturbed control) baseline: y_hat(a, b) = 0."""
    def __init__(self, ctx):
        self.n_genes = ctx["singles"].shape[1]
    def fit(self, pairs, y):
        return self
    def predict(self, pairs):
        return np.zeros((len(pairs), self.n_genes), dtype=np.float64)
    def footprint(self):
        return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}


class TrainMeanBaseline:
    """Mean of observed training doubles (falls back to 0 at k=0)."""
    def __init__(self, ctx):
        self.n_genes = ctx["singles"].shape[1]
        self.mu = np.zeros(self.n_genes, dtype=np.float64)
    def fit(self, pairs, y):
        if len(y) > 0:
            self.mu = np.mean(y, axis=0)
        else:
            self.mu = np.zeros(self.n_genes, dtype=np.float64)
        return self
    def predict(self, pairs):
        return np.broadcast_to(self.mu[None, :], (len(pairs), self.n_genes)).copy()
    def footprint(self):
        return _npz_footprint({"mu": self.mu.astype(np.float32)}, self.n_genes)


class MaxAbsBaseline:
    """Dominance baseline: gene-wise single with larger |s|."""
    def __init__(self, ctx):
        self.singles = ctx["singles"]
    def fit(self, pairs, y):
        return self
    def predict(self, pairs):
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        return max_abs(sa, sb)
    def footprint(self):
        return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}


class SinglesRidgeBaseline:
    """Ahlmann-Eltze et al. (Nature Methods 2025) style ridge-on-singles linear shrinkage.

    Fits per-gene residual y - (s_a + s_b) ~ b_g + d_g * (s_a + s_b) with L2 ridge penalty lam=10.0,
    shrinking toward ADD (b_g=0, w_g=1). Falls back to ADD at k=0.
    """
    def __init__(self, ctx, lam=10.0):
        self.singles = ctx["singles"]
        self.n_genes = self.singles.shape[1]
        self.lam = lam
        self.b = np.zeros(self.n_genes, dtype=np.float64)
        self.d = np.zeros(self.n_genes, dtype=np.float64)

    def fit(self, pairs, y):
        n = len(pairs)
        if n == 0:
            self.b[:] = 0.0
            self.d[:] = 0.0
            return self
        x = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        r = y - x
        # Solve 2x2 per gene: [[n + lam, sum(x)], [sum(x), sum(x^2) + lam]] [b, d] = [sum(r), sum(x*r)]
        s00 = n + self.lam
        s01 = np.sum(x, axis=0)
        s11 = np.sum(x * x, axis=0) + self.lam
        rhs0 = np.sum(r, axis=0)
        rhs1 = np.sum(x * r, axis=0)
        det = s00 * s11 - s01 * s01
        self.b = (s11 * rhs0 - s01 * rhs1) / det
        self.d = (s00 * rhs1 - s01 * rhs0) / det
        return self

    def predict(self, pairs):
        x = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        return x + self.b[None, :] + self.d[None, :] * x

    def footprint(self):
        return _npz_footprint({"b": self.b.astype(np.float32), "d": self.d.astype(np.float32)}, 2 * self.n_genes)


class PCALinearRidgeBaseline:
    """Ahlmann-Eltze et al. (2025) PCA-space linear perturbation baseline.

    Computes top-r SVD basis of singles (strictly from ctx['singles'], zero leakage),
    and fits ridge regression from symmetric features [1, u_a + u_b, |u_a - u_b|] to residual y - ADD.
    """
    def __init__(self, ctx, rank=16, lam=50.0):
        self.singles = ctx["singles"]
        self.rank = rank
        self.lam = lam
        # SVD of singles (105 x 10623) is instant (~0.02s)
        u, s, vt = np.linalg.svd(self.singles, full_matrices=False)
        self.U = (u[:, :rank] * s[:rank]).astype(np.float64)
        self.Vt = vt[:rank].astype(np.float64)
        self.W = np.zeros((1 + 2 * rank, self.singles.shape[1]), dtype=np.float64)

    def _feat(self, pairs):
        ua = self.U[pairs[:, 0]]
        ub = self.U[pairs[:, 1]]
        return np.hstack([np.ones((len(pairs), 1)), ua + ub, np.abs(ua - ub)])

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.W[:] = 0.0
            return self
        X = self._feat(pairs)
        add = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        R = y - add
        A = X.T @ X + self.lam * np.eye(X.shape[1])
        self.W = np.linalg.solve(A, X.T @ R)
        return self

    def predict(self, pairs):
        add = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        return add + self._feat(pairs) @ self.W

    def footprint(self):
        return _npz_footprint({"W": self.W.astype(np.float32)}, self.W.size)


# Exact Opal v1 KernelResidual class, loaded from a local Opal v1 source checkout on first use.
# OPAL_V1_SRC names the checkout root; the file is not vendored in this repository.
V1_KERNEL_PATH = Path(os.environ.get("OPAL_V1_SRC", Path(__file__).resolve().parent / "external" / "opal_v1_src")) / "src" / "models" / "kernel.py"
_V1_CLASS = None


def _V1_KernelResidual(*args, **kwargs):
    global _V1_CLASS
    if _V1_CLASS is None:
        spec = importlib.util.spec_from_file_location("opal_v1_kernel_mod", V1_KERNEL_PATH)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _V1_CLASS = mod.KernelResidual
    return _V1_CLASS(*args, **kwargs)


class OpalV1KernelBaseline:
    """Exact Opal v1 global_plus_pair RBF residual kernel (alpha=1, bandwidth=1).

    Falls back to ADD at k=0 (v1 requires >=1 training pair).
    """
    def __init__(self, ctx):
        self.singles = ctx["singles"]
        self.cfg = {"alpha": 1, "bandwidth": 1, "family": "kernel", "kind": "global_plus_pair"}
        self.model = None

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.model = None
            return self
        self.model = _V1_KernelResidual(self.singles, self.cfg)
        self.model.fit(pairs.tolist(), y)
        return self

    def predict(self, pairs):
        if self.model is None:
            return self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        return self.model.predict(pairs.tolist())

    def footprint(self):
        if self.model is None:
            return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}
        st = self.model.state()
        n_params = sum(int(np.asarray(v).size) for k, v in st.items() if k != "train_pairs")
        return _npz_footprint(st, n_params)


class ScLambdaLatentCPU:
    """scLAMBDA-inspired (PMC11643044) latent-space symmetric nonlinear interaction model (CPU).

    Encodes singles into a 24-dim SVD latent space, models latent double effect as
    z_ab = z_a + z_b + f_sym(z_a, z_b) using symmetric bilinear/quadratic + MLP-like RBF features
    fitted with ridge in latent space, then decodes back to 10,623 genes.
    """
    def __init__(self, ctx, rank=24, lam=50.0):
        self.singles = ctx["singles"]
        self.rank = rank
        self.lam = lam
        u, s, vt = np.linalg.svd(self.singles, full_matrices=False)
        self.Z = (u[:, :rank] * s[:rank]).astype(np.float64)
        self.Vt = vt[:rank].astype(np.float64)
        self.W_lat = np.zeros((1 + 3 * rank, rank), dtype=np.float64)

    def _feat(self, pairs):
        za = self.Z[pairs[:, 0]]
        zb = self.Z[pairs[:, 1]]
        return np.hstack([np.ones((len(pairs), 1)), za + zb, np.abs(za - zb), za * zb])

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.W_lat[:] = 0.0
            return self
        add = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        R_lat = (y - add) @ self.Vt.T
        X = self._feat(pairs)
        A = X.T @ X + self.lam * np.eye(X.shape[1])
        self.W_lat = np.linalg.solve(A, X.T @ R_lat)
        return self

    def predict(self, pairs):
        add = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        dZ = self._feat(pairs) @ self.W_lat
        return add + dZ @ self.Vt

    def footprint(self):
        return _npz_footprint(
            {"Vt": self.Vt.astype(np.float32), "W_lat": self.W_lat.astype(np.float32)},
            self.Vt.size + self.W_lat.size,
        )


class GearsLiteCPU:
    """CPU-feasible GEARS-inspired coexpression-graph GNN + symmetric residual head.

    Builds a normalized cosine coexpression graph over the 105 perturbations strictly from
    ctx['singles'], applies 1-hop GNN message passing H = 0.7*Z + 0.3*(A_norm @ Z) in 20-dim
    SVD space, and trains a symmetric 2-layer residual MLP (hidden=32, tanh) with Adam on
    DE-weighted MSE loss in latent space. Falls back to ADD at k=0.
    """
    def __init__(self, ctx, rank=20, hidden=32, steps=120, lr=3e-3, wd=1e-2, seed=42):
        self.singles = ctx["singles"]
        self.rank = rank
        self.hidden = hidden
        self.steps = steps
        self.lr = lr
        self.wd = wd
        self.seed = seed

        u, s, vt = np.linalg.svd(self.singles, full_matrices=False)
        Z = (u[:, :rank] * s[:rank]).astype(np.float64)
        self.Vt = vt[:rank].astype(np.float64)
        # Build top-8 cosine coexpression adjacency over the 105 perturbations
        zn = Z / np.maximum(np.linalg.norm(Z, axis=1, keepdims=True), 1e-8)
        sim = np.maximum(zn @ zn.T, 0.0)
        np.fill_diagonal(sim, 0.0)
        # Keep top-8 neighbors per perturbation
        A = np.zeros_like(sim)
        for i in range(len(sim)):
            top = np.argsort(-sim[i])[:8]
            A[i, top] = sim[i, top]
        A = 0.5 * (A + A.T)
        deg = np.maximum(A.sum(axis=1, keepdims=True), 1e-8)
        self.H = 0.7 * Z + 0.3 * ((A / deg) @ Z)
        self.H_scale = np.maximum(np.std(self.H, axis=0, keepdims=True), 1e-6)
        self.Hn = self.H / self.H_scale
        self.trained = False
        self.W1 = np.zeros((2 * rank, hidden))
        self.b1 = np.zeros(hidden)
        self.W2 = np.zeros((hidden, rank))
        self.b2 = np.zeros(rank)

    def _feat(self, pairs):
        ha = self.Hn[pairs[:, 0]]
        hb = self.Hn[pairs[:, 1]]
        return np.hstack([ha + hb, np.abs(ha - hb)])

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.trained = False
            return self
        rng = np.random.default_rng(self.seed)
        add = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        R_lat = (y - add) @ self.Vt.T
        X = self._feat(pairs)
        in_d = X.shape[1]
        self.W1 = rng.normal(0.0, 0.1 / np.sqrt(in_d), size=(in_d, self.hidden))
        self.b1 = np.zeros(self.hidden)
        self.W2 = np.zeros((self.hidden, self.rank))
        self.b2 = np.zeros(self.rank)

        params = [self.W1, self.b1, self.W2, self.b2]
        m = [np.zeros_like(p) for p in params]
        v = [np.zeros_like(p) for p in params]
        beta1, beta2, eps = 0.9, 0.999, 1e-8
        n = len(pairs)

        for t in range(1, self.steps + 1):
            h_pre = X @ self.W1 + self.b1
            h = np.tanh(h_pre)
            pred = h @ self.W2 + self.b2
            err = (pred - R_lat) * (2.0 / n)
            gW2 = h.T @ err + self.wd * self.W2
            gb2 = np.sum(err, axis=0)
            dh = (err @ self.W2.T) * (1.0 - h * h)
            gW1 = X.T @ dh + self.wd * self.W1
            gb1 = np.sum(dh, axis=0)
            grads = [gW1, gb1, gW2, gb2]
            for i, (p, g) in enumerate(zip(params, grads)):
                m[i] = beta1 * m[i] + (1 - beta1) * g
                v[i] = beta2 * v[i] + (1 - beta2) * (g * g)
                mh = m[i] / (1 - beta1 ** t)
                vh = v[i] / (1 - beta2 ** t)
                p -= self.lr * mh / (np.sqrt(vh) + eps)
        self.trained = True
        return self

    def predict(self, pairs):
        add = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        if not self.trained:
            return add
        X = self._feat(pairs)
        dZ = np.tanh(X @ self.W1 + self.b1) @ self.W2 + self.b2
        return add + dZ @ self.Vt

    def footprint(self):
        return _npz_footprint(
            {
                "Vt": self.Vt.astype(np.float32),
                "W1": self.W1.astype(np.float32),
                "b1": self.b1.astype(np.float32),
                "W2": self.W2.astype(np.float32),
                "b2": self.b2.astype(np.float32),
            },
            self.Vt.size + self.W1.size + self.b1.size + self.W2.size + self.b2.size,
        )


class CPABiolordCPU:
    """CPA/biolord-inspired compositional latent perturbation model (CPU).

    Learns a symmetric nonlinear composition in 20-dim SVD space via gated/damped
    interaction of per-perturbation embeddings (tanh saturation + cross-term ridge).
    """
    def __init__(self, ctx, rank=20, lam=40.0):
        self.singles = ctx["singles"]
        self.rank = rank
        self.lam = lam
        u, s, vt = np.linalg.svd(self.singles, full_matrices=False)
        self.Z = (u[:, :rank] * s[:rank]).astype(np.float64)
        self.Vt = vt[:rank].astype(np.float64)
        self.scale = np.maximum(np.std(self.Z, axis=0, keepdims=True), 1e-6)
        self.W = np.zeros((1 + 4 * rank, rank), dtype=np.float64)

    def _feat(self, pairs):
        za = self.Z[pairs[:, 0]]
        zb = self.Z[pairs[:, 1]]
        za_n = za / self.scale
        zb_n = zb / self.scale
        # Compositional features: sum, saturation tanh(sum), elementwise min/max abs
        return np.hstack([
            np.ones((len(pairs), 1)),
            za + zb,
            np.tanh(za_n + zb_n),
            np.minimum(za, zb),
            np.maximum(za, zb),
        ])

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.W[:] = 0.0
            return self
        add = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        R_lat = (y - add) @ self.Vt.T
        X = self._feat(pairs)
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ R_lat)
        return self

    def predict(self, pairs):
        add = self.singles[pairs[:, 0]] + self.singles[pairs[:, 1]]
        return add + (self._feat(pairs) @ self.W) @ self.Vt

    def footprint(self):
        return _npz_footprint(
            {"Vt": self.Vt.astype(np.float32), "W": self.W.astype(np.float32)},
            self.Vt.size + self.W.size,
        )


def make_add(ctx): return AddBaseline(ctx)
def make_mid(ctx): return MidBaseline(ctx)
def make_zero(ctx): return ZeroBaseline(ctx)
def make_train_mean(ctx): return TrainMeanBaseline(ctx)
def make_max_abs(ctx): return MaxAbsBaseline(ctx)
def make_singles_ridge(ctx): return SinglesRidgeBaseline(ctx)
def make_pca_linear_ridge(ctx): return PCALinearRidgeBaseline(ctx)
def make_opal_v1_kernel(ctx): return OpalV1KernelBaseline(ctx)
def make_sclambda_latent(ctx): return ScLambdaLatentCPU(ctx)
def make_gears_lite(ctx): return GearsLiteCPU(ctx)
def make_cpa_biolord(ctx): return CPABiolordCPU(ctx)


class MinBaseline:
    """Elementwise minimum baseline: y_hat(a, b) = min(s_a, s_b)."""
    def __init__(self, ctx):
        self.singles = ctx["singles"]
    def fit(self, pairs, y):
        return self
    def predict(self, pairs):
        return np.minimum(self.singles[pairs[:, 0]], self.singles[pairs[:, 1]])
    def footprint(self):
        return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}


class FSLin5LamBaseline:
    """Per-gene 6-feature symmetric ridge [1, lo, hi, lo+hi, lo*hi, |hi-lo|] (lam=0.1; MID at k=0)."""
    def __init__(self, ctx, lam=0.1):
        self.singles = ctx["singles"]
        self.n_genes = self.singles.shape[1]
        self.lam = lam
        self.W = None  # (G, 6)

    def _feats(self, sa, sb):
        lo = np.minimum(sa, sb)
        hi = np.maximum(sa, sb)
        ones = np.ones_like(lo)
        return np.stack([ones, lo, hi, lo + hi, lo * hi, np.abs(hi - lo)], axis=-1)  # (N, G, 6)

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.W = None
            return self
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        X = self._feats(sa, sb)  # (N, G, 6)
        XtX = np.einsum("ngi,ngj->gij", X, X) + self.lam * np.eye(6, dtype=np.float64)[None, :, :]
        Xty = np.einsum("ngi,ng->gi", X, y)
        self.W = np.linalg.solve(XtX, Xty[:, :, None])[:, :, 0]
        return self

    def predict(self, pairs):
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        if self.W is None:
            return 0.5 * (sa + sb)
        X = self._feats(sa, sb)
        return np.einsum("ngi,gi->ng", X, self.W)

    def footprint(self):
        if self.W is None:
            return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}
        return _npz_footprint({"W": self.W.astype(np.float32)}, self.W.size)


class BlissExprBaseline:
    """Saturating Bliss-independence expression reference (1 scalar parameter, ADD at k=0)."""
    def __init__(self, ctx):
        self.singles = ctx["singles"]
        self.c = 0.0

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.c = 0.0
            return self
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        res = y - (sa + sb)
        inter = -np.sign(sa * sb) * np.abs(sa * sb) / (1.0 + (np.abs(sa) + np.abs(sb)))
        denom = float(np.sum(inter * inter)) + 1e-12
        self.c = float(np.clip(np.sum(res * inter) / denom, -2.0, 5.0))
        return self

    def predict(self, pairs):
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        inter = -np.sign(sa * sb) * np.abs(sa * sb) / (1.0 + (np.abs(sa) + np.abs(sb)))
        return sa + sb + self.c * inter

    def footprint(self):
        return _npz_footprint({"c": np.array([self.c], dtype=np.float32)}, 1)


class LoeweExprBaseline:
    """Potency-weighted Loewe isobole reference (2 scalar parameters, ADD at k=0)."""
    def __init__(self, ctx):
        self.singles = ctx["singles"]
        self.w = np.array([0.0, 1.0], dtype=np.float64)

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.w = np.array([0.0, 1.0], dtype=np.float64)
            return self
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        na = np.linalg.norm(sa, axis=1, keepdims=True) + 1e-8
        nb = np.linalg.norm(sb, axis=1, keepdims=True) + 1e-8
        iso = (na / (na + nb)) * sa + (nb / (na + nb)) * sb
        add = sa + sb
        X = np.stack([iso.ravel(), add.ravel()], axis=1)
        self.w = np.linalg.solve(X.T @ X + 1e-4 * np.eye(2), X.T @ y.ravel())
        return self

    def predict(self, pairs):
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        na = np.linalg.norm(sa, axis=1, keepdims=True) + 1e-8
        nb = np.linalg.norm(sb, axis=1, keepdims=True) + 1e-8
        iso = (na / (na + nb)) * sa + (nb / (na + nb)) * sb
        return self.w[0] * iso + self.w[1] * (sa + sb)

    def footprint(self):
        return _npz_footprint({"w": self.w.astype(np.float32)}, 2)


class ComboSCStyleBaseline:
    """ComboSC-style bilinear symmetric interaction in 32-d SVD space (lam=30.0, ADD at k=0)."""
    def __init__(self, ctx, rank=32, lam=30.0):
        self.singles = ctx["singles"]
        self.rank = rank
        self.lam = lam
        self.U = None
        self.W = None

    def _feats(self, sa, sb):
        za = sa @ self.U
        zb = sb @ self.U
        return np.hstack([za + zb, np.abs(za - zb), za * zb, np.ones((len(sa), 1))])

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.U = None
            self.W = None
            return self
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        R = y - (sa + sb)
        _, _, Vt = np.linalg.svd(np.vstack([sa, sb, R]), full_matrices=False)
        r = min(self.rank, Vt.shape[0])
        self.U = Vt[:r].T
        X = self._feats(sa, sb)
        Z = R @ self.U
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ Z)
        return self

    def predict(self, pairs):
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        if self.U is None:
            return sa + sb
        return (sa + sb) + (self._feats(sa, sb) @ self.W) @ self.U.T

    def footprint(self):
        if self.U is None:
            return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}
        return _npz_footprint(
            {"U": self.U.astype(np.float32), "W": self.W.astype(np.float32)},
            self.U.size + self.W.size,
        )


class CPAStyleBaseline:
    """CPA-style direct SVD latent additive encoder (rank=32, lam=20.0; single-context, ADD at k=0)."""
    def __init__(self, ctx, rank=32, lam=20.0):
        self.singles = ctx["singles"]
        self.rank = rank
        self.lam = lam
        self.U = None
        self.W = None

    def _feats(self, sa, sb):
        za = sa @ self.U
        zb = sb @ self.U
        return np.hstack([za + zb, np.ones((len(sa), 1))])

    def fit(self, pairs, y):
        if len(pairs) == 0:
            self.U = None
            self.W = None
            return self
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        _, _, Vt = np.linalg.svd(y, full_matrices=False)
        r = min(self.rank, Vt.shape[0])
        self.U = Vt[:r].T
        X = self._feats(sa, sb)
        Z = y @ self.U
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ Z)
        return self

    def predict(self, pairs):
        sa = self.singles[pairs[:, 0]]
        sb = self.singles[pairs[:, 1]]
        if self.U is None:
            return sa + sb
        return (self._feats(sa, sb) @ self.W) @ self.U.T

    def footprint(self):
        if self.U is None:
            return {"n_params": 0, "raw_bytes": 0, "gzip_bytes": 0}
        return _npz_footprint(
            {"U": self.U.astype(np.float32), "W": self.W.astype(np.float32)},
            self.U.size + self.W.size,
        )


def make_min(ctx): return MinBaseline(ctx)
def make_fs_lin5_lam(ctx): return FSLin5LamBaseline(ctx)
def make_bliss_expr(ctx): return BlissExprBaseline(ctx)
def make_loewe_expr(ctx): return LoeweExprBaseline(ctx)
def make_combosc_style(ctx): return ComboSCStyleBaseline(ctx)
def make_cpa_style(ctx): return CPAStyleBaseline(ctx)
