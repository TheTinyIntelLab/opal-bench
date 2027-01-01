# SPDX-License-Identifier: GPL-3.0-only
"""First-class registered baselines and CPU-feasible frontier reimplementations
for the emeraldbay-chem Opal-Bench track.

All methods implement:
  - fit(train_records)
  - adapt(support_records) / reset_adapt()  (for few-shot k > 0)
  - predict(records) -> (N, G)
  - footprint() -> {n_params, raw_bytes, gzip_bytes}
and guarantee exact pair-order symmetry f(A, B) == f(B, A).
"""
from __future__ import annotations
import numpy as np
from harness import serialize_footprint
from opal_bench.pair_rules import max_abs


def _get_singles(ds, r: dict, dose_mode: str = "nearest") -> tuple[np.ndarray, np.ndarray]:
    if "y_a" in r and "y_b" in r:
        return r["y_a"], r["y_b"]
    ya = ds.estimate_single(r["context"], r["drug_a"], r["dose_a"], mode=dose_mode)
    yb = ds.estimate_single(r["context"], r["drug_b"], r["dose_b"], mode=dose_mode)
    return ya, yb


def _get_pair_singles_matrix(ds, records: list[dict], dose_mode: str = "nearest"):
    YA = np.empty((len(records), ds.n_genes), dtype=np.float64)
    YB = np.empty((len(records), ds.n_genes), dtype=np.float64)
    for i, r in enumerate(records):
        ya, yb = _get_singles(ds, r, dose_mode=dose_mode)
        YA[i] = ya
        YB[i] = yb
    return YA, YB


class BaseEntrant:
    def __init__(self, ds):
        self.ds = ds
        self._adapt_shift = None

    def fit(self, train_records: list[dict]):
        pass

    def reset_adapt(self):
        self._adapt_shift = None

    def adapt(self, support_records: list[dict]):
        # Default: non-adaptive baselines ignore support_records
        pass

    def footprint(self) -> dict:
        return self._footprint({})

    def _footprint(self, arrays):
        if self._adapt_shift is not None:
            arrays = {**arrays, "adapt_shift": self._adapt_shift}
        return serialize_footprint(arrays, sum(array.size for array in arrays.values()))


# 1. ZERO
class ZeroBaseline(BaseEntrant):
    def predict(self, records: list[dict]) -> np.ndarray:
        return np.zeros((len(records), self.ds.n_genes), dtype=np.float64)


# 2. ADD (Anchor baseline)
class AddBaseline(BaseEntrant):
    def predict(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="nearest")
        return YA + YB


# 3. MID (0.5 * (yA + yB))
class MidBaseline(BaseEntrant):
    def predict(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="nearest")
        return 0.5 * (YA + YB)


# 4. MAX_ABS (gene-wise dominant single)
class MaxAbsBaseline(BaseEntrant):
    def predict(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="nearest")
        return max_abs(YA, YB)


# 5. BLISS_EXPR (saturating Bliss-independence expression reference)
class BlissExprBaseline(BaseEntrant):
    """y_hat = yA + yB - c * sign(yA * yB) * |yA * yB| / (1 + |yA| + |yB|)
    with scalar saturation strength c fitted on training data (1 parameter)."""
    def __init__(self, ds):
        super().__init__(ds)
        self.c = 0.0

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="nearest")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        res = Y - (YA + YB)
        # Bliss saturating interaction term (symmetric in A, B)
        inter = -np.sign(YA * YB) * np.abs(YA * YB) / (1.0 + np.abs(YA) + np.abs(YB))
        denom = float(np.sum(inter * inter)) + 1e-12
        self.c = float(np.clip(np.sum(res * inter) / denom, -2.0, 5.0))

    def predict(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="nearest")
        inter = -np.sign(YA * YB) * np.abs(YA * YB) / (1.0 + np.abs(YA) + np.abs(YB))
        return YA + YB + self.c * inter

    def footprint(self) -> dict:
        arr = np.array([self.c], dtype=np.float32)
        return self._footprint({"c": arr})


# 6. LOEWE_EXPR (dose/potency-weighted Loewe-style isobole reference)
class LoeweExprBaseline(BaseEntrant):
    """Weighted isobole combination: w_A = ||yA||^p / (||yA||^p + ||yB||^p),
    y_hat = alpha * (w_A * yA + w_B * yB) + beta * (yA + yB), symmetric in A, B (2 params)."""
    def __init__(self, ds):
        super().__init__(ds)
        self.w = np.array([0.0, 1.0], dtype=np.float64)

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        na = np.linalg.norm(YA, axis=1, keepdims=True) + 1e-8
        nb = np.linalg.norm(YB, axis=1, keepdims=True) + 1e-8
        wa = na / (na + nb)
        wb = nb / (na + nb)
        iso = wa * YA + wb * YB
        add = YA + YB
        X = np.stack([iso.ravel(), add.ravel()], axis=1)
        y = Y.ravel()
        self.w = np.linalg.solve(X.T @ X + 1e-4 * np.eye(2), X.T @ y)

    def predict(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        na = np.linalg.norm(YA, axis=1, keepdims=True) + 1e-8
        nb = np.linalg.norm(YB, axis=1, keepdims=True) + 1e-8
        wa = na / (na + nb)
        wb = nb / (na + nb)
        return self.w[0] * (wa * YA + wb * YB) + self.w[1] * (YA + YB)

    def footprint(self) -> dict:
        return self._footprint({"w": self.w.astype(np.float32)})


# 7. SINGLES_RIDGE (per-gene symmetric ridge on [yA+yB, |yA-yB|, 1] + few-shot adaptation)
class SinglesRidgeBaseline(BaseEntrant):
    def __init__(self, ds, lam: float = 10.0):
        super().__init__(ds)
        self.lam = lam
        self.W = None  # (3, G)
        self._base_W = None

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        G = self.ds.n_genes
        S = YA + YB
        D = np.abs(YA - YB)
        W = np.zeros((3, G), dtype=np.float64)
        # Solve per-gene 3x3 ridge around ADD prior [1, 0, 0]
        prior = np.array([1.0, 0.0, 0.0])
        for g in range(G):
            Xg = np.column_stack([S[:, g], D[:, g], np.ones(len(Y))])
            A = Xg.T @ Xg + self.lam * np.eye(3)
            b = Xg.T @ Y[:, g] + self.lam * prior
            W[:, g] = np.linalg.solve(A, b)
        self.W = W
        self._base_W = W.copy()

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        # Few-shot target-context mean residual shift (shrinkage)
        base_p = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        res = Y - base_p
        k = len(support_records)
        self._adapt_shift = (k / (k + 5.0)) * np.mean(res, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        S = YA + YB
        D = np.abs(YA - YB)
        return S * self.W[0] + D * self.W[1] + self.W[2]

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        if self._adapt_shift is not None:
            P = P + self._adapt_shift
        return P

    def footprint(self) -> dict:
        w32 = self.W.astype(np.float32)
        return self._footprint({"W": w32})


# 8. OPAL_V1_EMERALDBAY (exact v1.0.0 ContextualKernel pooled_sum config)
class OpalV1KernelBaseline(BaseEntrant):
    """Exact v1.0.0 ContextualKernel: alpha=0.01, bandwidth=4.0, context_bandwidth=1.0,
    context_weight=1.0, global_weight=0.0, kind='pooled_sum'."""
    def __init__(self, ds):
        super().__init__(ds)
        self.alpha = 0.01
        self.bw = 4.0
        self.ctx_bw = 1.0

    def _pair_feat(self, YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        return (YA + YB - self.pair_mean) / self.pair_scale

    def _ctx_feat(self, records: list[dict]) -> np.ndarray:
        C = np.stack([self.ds.controls[r["context"]] for r in records], axis=0)
        return (C - self.ctx_mean) / self.ctx_scale

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="nearest")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        S = YA + YB
        self.pair_mean = np.mean(S, axis=0)
        self.pair_scale = np.std(S, axis=0) + 1e-6
        C = np.stack([self.ds.controls[r["context"]] for r in train_records], axis=0)
        self.ctx_mean = np.mean(C, axis=0)
        self.ctx_scale = np.std(C, axis=0) + 1e-6

        Zp = self._pair_feat(YA, YB)
        Zc = self._ctx_feat(train_records)
        # Normalize distances by sqrt(G) as in v1 reference_distance / context_distance
        zp2 = np.sum(Zp * Zp, axis=1, keepdims=True)
        dp = np.maximum(zp2 + zp2.T - 2.0 * (Zp @ Zp.T), 0.0) / self.ds.n_genes
        zc2 = np.sum(Zc * Zc, axis=1, keepdims=True)
        dc = np.maximum(zc2 + zc2.T - 2.0 * (Zc @ Zc.T), 0.0) / self.ds.n_genes
        self.ref_dist = float(np.median(np.sqrt(dp[dp > 0]))) + 1e-6
        self.ctx_dist = float(np.median(np.sqrt(dc[dc > 0]))) + 1e-6

        K = np.exp(-dp / (2.0 * (self.bw * self.ref_dist) ** 2)) * np.exp(-dc / (2.0 * (self.ctx_bw * self.ctx_dist) ** 2))
        R = Y - S
        self.coef = np.linalg.solve(K + self.alpha * np.eye(len(train_records)), R)
        self.Zp_tr = Zp
        self.Zc_tr = Zc

    def predict(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="nearest")
        S = YA + YB
        Zp = self._pair_feat(YA, YB)
        Zc = self._ctx_feat(records)
        zp2 = np.sum(Zp * Zp, axis=1, keepdims=True)
        zpt2 = np.sum(self.Zp_tr * self.Zp_tr, axis=1, keepdims=True)
        dp = np.maximum(zp2 + zpt2.T - 2.0 * (Zp @ self.Zp_tr.T), 0.0) / self.ds.n_genes
        zc2 = np.sum(Zc * Zc, axis=1, keepdims=True)
        zct2 = np.sum(self.Zc_tr * self.Zc_tr, axis=1, keepdims=True)
        dc = np.maximum(zc2 + zct2.T - 2.0 * (Zc @ self.Zc_tr.T), 0.0) / self.ds.n_genes
        K = np.exp(-dp / (2.0 * (self.bw * self.ref_dist) ** 2)) * np.exp(-dc / (2.0 * (self.ctx_bw * self.ctx_dist) ** 2))
        return S + K @ self.coef

    def footprint(self) -> dict:
        arrs = {
            "coef": self.coef.astype(np.float32),
            "Zp": self.Zp_tr.astype(np.float32),
            "Zc": self.Zc_tr.astype(np.float32),
        }
        return self._footprint(arrs)


# 9. CPA_STYLE (Compositional Perturbation Autoencoder style in SVD latent space)
class CPAStyleBaseline(BaseEntrant):
    """Latent context + symmetric additive drug embedding * log-dose nonlinearity -> SVD decoder."""
    def __init__(self, ds, rank: int = 32, lam: float = 20.0):
        super().__init__(ds)
        self.rank = rank
        self.lam = lam

    def _encode_inputs(self, records: list[dict], YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        # Context basal PCA + symmetric additive latent single + log-dose
        C = np.stack([self.ds.controls[r["context"]] for r in records], axis=0)
        zc = (C - self.c_mean) @ self.Uc  # (N, rc)
        za = YA @ self.U  # (N, rank)
        zb = YB @ self.U  # (N, rank)
        la = np.array([np.log10(r["dose_a"] + 1e-6) for r in records])[:, None]
        lb = np.array([np.log10(r["dose_b"] + 1e-6) for r in records])[:, None]
        # Symmetric nonlinear dose-scaled latent perturbation
        sa = np.tanh(0.5 * la) * za
        sb = np.tanh(0.5 * lb) * zb
        return np.hstack([za + zb, sa + sb, zc, np.ones((len(records), 1))])

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="log_linear")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        # Fit SVD on training expression effects
        _, _, Vt = np.linalg.svd(Y, full_matrices=False)
        self.U = Vt[: self.rank].T  # (G, rank)
        C = np.stack([self.ds.controls[r["context"]] for r in train_records], axis=0)
        self.c_mean = C.mean(axis=0)
        _, _, Vc = np.linalg.svd(C - self.c_mean, full_matrices=False)
        self.Uc = Vc[:16].T  # (G, 16)

        X = self._encode_inputs(train_records, YA, YB)
        Z_target = Y @ self.U  # (N, rank)
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ Z_target)

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 6.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="log_linear")
        X = self._encode_inputs(records, YA, YB)
        return (X @ self.W) @ self.U.T

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        arrs = {"U": self.U.astype(np.float32), "Uc": self.Uc.astype(np.float32), "W": self.W.astype(np.float32)}
        return self._footprint(arrs)


# 10. CHEMCPA_STYLE (RDKit ECFP4 + physchem + Hill dose + latent decoder)
class ChemCPAStyleBaseline(BaseEntrant):
    """chemCPA-style: RDKit Morgan ECFP4 + physchem descriptors + Hill dose + additive single prior."""
    def __init__(self, ds, rank: int = 32, lam: float = 50.0):
        super().__init__(ds)
        self.rank = rank
        self.lam = lam

    def _chem_feat(self, records: list[dict], YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        fa = np.stack([self.ds.drug_feats[r["drug_a"]] for r in records], axis=0)
        fb = np.stack([self.ds.drug_feats[r["drug_b"]] for r in records], axis=0)
        # Project chemical descriptors to 16-d PCA
        ca = (fa - self.f_mean) @ self.Uf
        cb = (fb - self.f_mean) @ self.Uf
        za = YA @ self.U
        zb = YB @ self.U
        la = np.array([np.log10(r["dose_a"] + 1e-6) for r in records])[:, None]
        lb = np.array([np.log10(r["dose_b"] + 1e-6) for r in records])[:, None]
        # Hill-like sigmoid dose scaling of chem features (symmetric)
        ha = 1.0 / (1.0 + np.exp(-la))
        hb = 1.0 / (1.0 + np.exp(-lb))
        chem_sym = ha * ca + hb * cb
        chem_prod = (ha * ca) * (hb * cb)
        return np.hstack([za + zb, np.abs(za - zb), chem_sym, chem_prod, np.ones((len(records), 1))])

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        R = Y - (YA + YB)
        _, _, Vt = np.linalg.svd(R, full_matrices=False)
        self.U = Vt[: self.rank].T
        all_f = np.stack(list(self.ds.drug_feats.values()), axis=0)
        self.f_mean = all_f.mean(axis=0)
        _, _, Vf = np.linalg.svd(all_f - self.f_mean, full_matrices=False)
        self.Uf = Vf[:12].T

        X = self._chem_feat(train_records, YA, YB)
        Z_res = R @ self.U
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ Z_res)

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 6.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        X = self._chem_feat(records, YA, YB)
        return (YA + YB) + (X @ self.W) @ self.U.T

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        arrs = {"U": self.U.astype(np.float32), "Uf": self.Uf.astype(np.float32), "W": self.W.astype(np.float32)}
        return self._footprint(arrs)


# 11. DEEPCE_MULTIDCP_STYLE (drug-structure x context-expression gated interaction network)
class DeepCEMultiDCPBaseline(BaseEntrant):
    """Symmetric drug-structure x context-expression gated interaction MLP in 32-d SVD space."""
    def __init__(self, ds, rank: int = 32, hidden: int = 64):
        super().__init__(ds)
        self.rank = rank
        self.hidden = hidden

    def _build_X(self, records: list[dict], YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        C = np.stack([self.ds.controls[r["context"]] for r in records], axis=0)
        zc = (C - self.c_mean) @ self.Uc
        fa = (np.stack([self.ds.drug_feats[r["drug_a"]] for r in records]) - self.f_mean) @ self.Uf
        fb = (np.stack([self.ds.drug_feats[r["drug_b"]] for r in records]) - self.f_mean) @ self.Uf
        za = YA @ self.U
        zb = YB @ self.U
        gate = np.tanh(zc[:, :12])
        inter = (fa + fb) * gate
        return np.hstack([za + zb, np.abs(za - zb), fa + fb, fa * fb, inter, zc])

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        R = Y - (YA + YB)
        _, _, Vt = np.linalg.svd(R, full_matrices=False)
        self.U = Vt[: self.rank].T
        C = np.stack([self.ds.controls[r["context"]] for r in train_records], axis=0)
        self.c_mean = C.mean(axis=0)
        _, _, Vc = np.linalg.svd(C - self.c_mean, full_matrices=False)
        self.Uc = Vc[:12].T
        all_f = np.stack(list(self.ds.drug_feats.values()), axis=0)
        self.f_mean = all_f.mean(axis=0)
        _, _, Vf = np.linalg.svd(all_f - self.f_mean, full_matrices=False)
        self.Uf = Vf[:12].T

        X = self._build_X(train_records, YA, YB)
        self.x_mean = X.mean(axis=0)
        self.x_std = X.std(axis=0) + 1e-6
        Xn = (X - self.x_mean) / self.x_std
        Z = R @ self.U

        rng = np.random.default_rng(42)
        self.W1 = rng.normal(0.0, 1.0 / np.sqrt(Xn.shape[1]), size=(Xn.shape[1], self.hidden))
        self.b1 = rng.normal(0.0, 0.2, size=(1, self.hidden))
        H = np.tanh(Xn @ self.W1 + self.b1)
        H_aug = np.hstack([H, Xn, np.ones((len(Xn), 1))])
        self.W2 = np.linalg.solve(H_aug.T @ H_aug + 40.0 * np.eye(H_aug.shape[1]), H_aug.T @ Z)

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 6.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        Xn = (self._build_X(records, YA, YB) - self.x_mean) / self.x_std
        H = np.tanh(Xn @ self.W1 + self.b1)
        H_aug = np.hstack([H, Xn, np.ones((len(Xn), 1))])
        return (YA + YB) + (H_aug @ self.W2) @ self.U.T

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        arrs = {
            "U": self.U.astype(np.float32), "Uc": self.Uc.astype(np.float32),
            "Uf": self.Uf.astype(np.float32), "W1": self.W1.astype(np.float32),
            "b1": self.b1.astype(np.float32), "W2": self.W2.astype(np.float32),
        }
        return self._footprint(arrs)


# 12. COMBOSC_STYLE (additive single-effect + low-rank bilinear synergy residual)
class ComboSCStyleBaseline(BaseEntrant):
    """ComboSC-style: symmetric additive single + low-rank bilinear (z_a * z_b) synergy residual."""
    def __init__(self, ds, rank: int = 32, lam: float = 30.0):
        super().__init__(ds)
        self.rank = rank
        self.lam = lam

    def _feats(self, YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        za = YA @ self.U
        zb = YB @ self.U
        return np.hstack([za + zb, np.abs(za - zb), za * zb, np.ones((len(YA), 1))])

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        R = Y - (YA + YB)
        _, _, Vt = np.linalg.svd(np.vstack([YA, YB, R]), full_matrices=False)
        self.U = Vt[: self.rank].T
        X = self._feats(YA, YB)
        Z = R @ self.U
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ Z)

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 6.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        X = self._feats(YA, YB)
        return (YA + YB) + (X @ self.W) @ self.U.T

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        arrs = {"U": self.U.astype(np.float32), "W": self.W.astype(np.float32)}
        return self._footprint(arrs)




# 13. TRAIN_MEAN (mean of training doubles)
class TrainMeanBaseline(BaseEntrant):
    def __init__(self, ds):
        super().__init__(ds)
        self.mu = np.zeros(ds.n_genes, dtype=np.float64)

    def fit(self, train_records: list[dict]):
        Y = np.stack([r["y"] for r in train_records], axis=0)
        self.mu = np.mean(Y, axis=0)

    def predict(self, records: list[dict]) -> np.ndarray:
        return np.broadcast_to(self.mu[None, :], (len(records), self.ds.n_genes)).copy()

    def footprint(self) -> dict:
        return self._footprint({"mu": self.mu.astype(np.float32)})


# 14. MIN (elementwise min(yA, yB))
class MinBaseline(BaseEntrant):
    def predict(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="nearest")
        return np.minimum(YA, YB)


# 15. FS_LIN5_LAM (per-gene 6-feature symmetric ridge [1, lo, hi, lo+hi, lo*hi, |hi-lo|], lam=0.1)
class FSLin5LamBaseline(BaseEntrant):
    def __init__(self, ds, lam: float = 0.1):
        super().__init__(ds)
        self.lam = lam
        self.W = None

    def _feats(self, YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        lo = np.minimum(YA, YB)
        hi = np.maximum(YA, YB)
        ones = np.ones_like(lo)
        return np.stack([ones, lo, hi, lo + hi, lo * hi, np.abs(hi - lo)], axis=-1)

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        X = self._feats(YA, YB)
        XtX = np.einsum("ngi,ngj->gij", X, X) + self.lam * np.eye(6, dtype=np.float64)[None, :, :]
        Xty = np.einsum("ngi,ng->gi", X, Y)
        self.W = np.linalg.solve(XtX, Xty[:, :, None])[:, :, 0]

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 5.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        X = self._feats(YA, YB)
        return np.einsum("ngi,gi->ng", X, self.W)

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        return self._footprint({"W": self.W.astype(np.float32)})


# 16. PCA_LINEAR_RIDGE (rank=16 SVD of singles + [1, ua+ub, |ua-ub|] ridge on residual, lam=50.0)
class PCALinearRidgeBaseline(BaseEntrant):
    def __init__(self, ds, rank: int = 16, lam: float = 50.0):
        super().__init__(ds)
        self.rank = rank
        self.lam = lam

    def _feats(self, YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        ua = YA @ self.U
        ub = YB @ self.U
        return np.hstack([np.ones((len(YA), 1)), ua + ub, np.abs(ua - ub)])

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        _, _, Vt = np.linalg.svd(np.vstack([YA, YB]), full_matrices=False)
        r = min(self.rank, Vt.shape[0])
        self.U = Vt[:r].T
        X = self._feats(YA, YB)
        R = Y - (YA + YB)
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ R)

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 6.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        return (YA + YB) + self._feats(YA, YB) @ self.W

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        return self._footprint({"U": self.U.astype(np.float32), "W": self.W.astype(np.float32)})


# 17. SCLAMBDA_LATENT_CPU (rank=24 SVD latent symmetric bilinear ridge on residual, lam=50.0)
class ScLambdaLatentBaseline(BaseEntrant):
    def __init__(self, ds, rank: int = 24, lam: float = 50.0):
        super().__init__(ds)
        self.rank = rank
        self.lam = lam

    def _feats(self, YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        za = YA @ self.U
        zb = YB @ self.U
        return np.hstack([np.ones((len(YA), 1)), za + zb, np.abs(za - zb), za * zb])

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        _, _, Vt = np.linalg.svd(np.vstack([YA, YB]), full_matrices=False)
        r = min(self.rank, Vt.shape[0])
        self.U = Vt[:r].T
        X = self._feats(YA, YB)
        Z = (Y - (YA + YB)) @ self.U
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ Z)

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 6.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        return (YA + YB) + (self._feats(YA, YB) @ self.W) @ self.U.T

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        return self._footprint({"U": self.U.astype(np.float32), "W": self.W.astype(np.float32)})


# 18. CPA_BIOLORD_CPU (rank=20 SVD compositional features [1, sum, tanh(sum), min, max], lam=50.0)
class CPABiolordBaseline(BaseEntrant):
    def __init__(self, ds, rank: int = 20, lam: float = 50.0):
        super().__init__(ds)
        self.rank = rank
        self.lam = lam

    def _feats(self, YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        za = YA @ self.U
        zb = YB @ self.U
        za_n = za / self.scale
        zb_n = zb / self.scale
        return np.hstack([np.ones((len(YA), 1)), za + zb, np.tanh(za_n + zb_n), np.minimum(za, zb), np.maximum(za, zb)])

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        all_s = np.vstack([YA, YB])
        _, _, Vt = np.linalg.svd(all_s, full_matrices=False)
        r = min(self.rank, Vt.shape[0])
        self.U = Vt[:r].T
        self.scale = np.maximum(np.std(all_s @ self.U, axis=0, keepdims=True), 1e-6)
        X = self._feats(YA, YB)
        Z = (Y - (YA + YB)) @ self.U
        self.W = np.linalg.solve(X.T @ X + self.lam * np.eye(X.shape[1]), X.T @ Z)

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 6.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        return (YA + YB) + (self._feats(YA, YB) @ self.W) @ self.U.T

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        return self._footprint({
            "U": self.U.astype(np.float32),
            "W": self.W.astype(np.float32),
            "scale": self.scale.astype(np.float32),
        })


# 19. GEARS_LITE_CPU (top-8 cosine drug coexpression 1-hop GNN + 2-layer tanh MLP in 20-d SVD space)
class GearsLiteBaseline(BaseEntrant):
    def __init__(self, ds, rank: int = 20, hidden: int = 32, steps: int = 120, lr: float = 3e-3, wd: float = 1e-2, seed: int = 42):
        super().__init__(ds)
        self.rank = rank
        self.hidden = hidden
        self.steps = steps
        self.lr = lr
        self.wd = wd
        self.seed = seed

    def _mp(self, Z: np.ndarray) -> np.ndarray:
        zn = Z / np.maximum(np.linalg.norm(Z, axis=1, keepdims=True), 1e-8)
        sim = np.maximum(zn @ self.drug_zn.T, 0.0)
        k = min(8, sim.shape[1])
        out = np.zeros_like(Z)
        for i in range(len(Z)):
            top = np.argsort(-sim[i])[:k]
            w = sim[i, top]
            s = float(np.sum(w))
            if s > 1e-8:
                out[i] = 0.7 * Z[i] + 0.3 * ((w / s) @ self.drug_Z[top])
            else:
                out[i] = Z[i]
        return out / self.H_scale

    def _feats(self, YA: np.ndarray, YB: np.ndarray) -> np.ndarray:
        ha = self._mp(YA @ self.U)
        hb = self._mp(YB @ self.U)
        return np.hstack([ha + hb, np.abs(ha - hb)])

    def fit(self, train_records: list[dict]):
        YA, YB = _get_pair_singles_matrix(self.ds, train_records, dose_mode="hill")
        Y = np.stack([r["y"] for r in train_records], axis=0)
        all_s = np.vstack([YA, YB])
        _, _, Vt = np.linalg.svd(all_s, full_matrices=False)
        r = min(self.rank, Vt.shape[0])
        self.U = Vt[:r].T

        # Build drug-level prototype profiles strictly from training records
        by_drug: dict[str, list[np.ndarray]] = {}
        for i, rec in enumerate(train_records):
            by_drug.setdefault(rec["drug_a"], []).append(YA[i])
            by_drug.setdefault(rec["drug_b"], []).append(YB[i])
        drugs = sorted(by_drug)
        D_mat = np.stack([np.mean(by_drug[d], axis=0) for d in drugs], axis=0)
        self.drug_Z = D_mat @ self.U
        self.drug_zn = self.drug_Z / np.maximum(np.linalg.norm(self.drug_Z, axis=1, keepdims=True), 1e-8)

        # Compute scale on training message-passed embeddings
        Z_all = all_s @ self.U
        zn = Z_all / np.maximum(np.linalg.norm(Z_all, axis=1, keepdims=True), 1e-8)
        sim = np.maximum(zn @ self.drug_zn.T, 0.0)
        k = min(8, sim.shape[1])
        H_raw = np.zeros_like(Z_all)
        for i in range(len(Z_all)):
            top = np.argsort(-sim[i])[:k]
            w = sim[i, top]
            s = float(np.sum(w))
            H_raw[i] = 0.7 * Z_all[i] + 0.3 * ((w / s) @ self.drug_Z[top]) if s > 1e-8 else Z_all[i]
        self.H_scale = np.maximum(np.std(H_raw, axis=0, keepdims=True), 1e-6)

        X = self._feats(YA, YB)
        R_lat = (Y - (YA + YB)) @ self.U
        rng = np.random.default_rng(self.seed)
        in_d = X.shape[1]
        self.W1 = rng.normal(0.0, 0.1 / np.sqrt(in_d), size=(in_d, self.hidden))
        self.b1 = np.zeros(self.hidden)
        self.W2 = np.zeros((self.hidden, r))
        self.b2 = np.zeros(r)
        params = [self.W1, self.b1, self.W2, self.b2]
        m_opt = [np.zeros_like(q) for q in params]
        v_opt = [np.zeros_like(q) for q in params]
        beta1, beta2, eps = 0.9, 0.999, 1e-8
        n = len(train_records)
        for t in range(1, self.steps + 1):
            h = np.tanh(X @ self.W1 + self.b1)
            pred = h @ self.W2 + self.b2
            err = (pred - R_lat) * (2.0 / n)
            gW2 = h.T @ err + self.wd * self.W2
            gb2 = np.sum(err, axis=0)
            dh = (err @ self.W2.T) * (1.0 - h * h)
            gW1 = X.T @ dh + self.wd * self.W1
            gb1 = np.sum(dh, axis=0)
            for i, (q, g) in enumerate(zip(params, [gW1, gb1, gW2, gb2])):
                m_opt[i] = beta1 * m_opt[i] + (1.0 - beta1) * g
                v_opt[i] = beta2 * v_opt[i] + (1.0 - beta2) * (g * g)
                mh = m_opt[i] / (1.0 - beta1 ** t)
                vh = v_opt[i] / (1.0 - beta2 ** t)
                q -= self.lr * mh / (np.sqrt(vh) + eps)

    def adapt(self, support_records: list[dict]):
        if not support_records:
            return
        P = self._predict_raw(support_records)
        Y = np.stack([r["y"] for r in support_records], axis=0)
        k = len(support_records)
        self._adapt_shift = (k / (k + 6.0)) * np.mean(Y - P, axis=0)

    def _predict_raw(self, records: list[dict]) -> np.ndarray:
        YA, YB = _get_pair_singles_matrix(self.ds, records, dose_mode="hill")
        X = self._feats(YA, YB)
        dZ = np.tanh(X @ self.W1 + self.b1) @ self.W2 + self.b2
        return (YA + YB) + dZ @ self.U.T

    def predict(self, records: list[dict]) -> np.ndarray:
        P = self._predict_raw(records)
        return P + self._adapt_shift if self._adapt_shift is not None else P

    def footprint(self) -> dict:
        arrs = {
            "U": self.U.astype(np.float32),
            "drug_Z": self.drug_Z.astype(np.float32),
            "W1": self.W1.astype(np.float32),
            "b1": self.b1.astype(np.float32),
            "W2": self.W2.astype(np.float32),
            "b2": self.b2.astype(np.float32),
            "H_scale": self.H_scale.astype(np.float32),
        }
        return self._footprint(arrs)


REGISTRY = {
    "ZERO": ZeroBaseline,
    "ADD": AddBaseline,
    "MID": MidBaseline,
    "MAX_ABS": MaxAbsBaseline,
    "BLISS_EXPR": BlissExprBaseline,
    "LOEWE_EXPR": LoeweExprBaseline,
    "SINGLES_RIDGE": SinglesRidgeBaseline,
    "OPAL_V1_EMERALDBAY": OpalV1KernelBaseline,
    "CPA_STYLE": CPAStyleBaseline,
    "CHEMCPA_STYLE": ChemCPAStyleBaseline,
    "DEEPCE_MULTIDCP_STYLE": DeepCEMultiDCPBaseline,
    "COMBOSC_STYLE": ComboSCStyleBaseline,
    "TRAIN_MEAN": TrainMeanBaseline,
    "MIN": MinBaseline,
    "FS_LIN5_LAM": FSLin5LamBaseline,
    "PCA_LINEAR_RIDGE": PCALinearRidgeBaseline,
    "SCLAMBDA_LATENT_CPU": ScLambdaLatentBaseline,
    "CPA_BIOLORD_CPU": CPABiolordBaseline,
    "GEARS_LITE_CPU": GearsLiteBaseline,
}
