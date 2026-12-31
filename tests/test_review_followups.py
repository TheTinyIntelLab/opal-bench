# SPDX-License-Identifier: GPL-3.0-only


def _stub_missing_rdkit():
    # CI installs only the core and test extras, so rdkit is absent there.
    # The helpers under test never build drug features, so a stub keeps the import working.
    try:
        import rdkit  # noqa: F401
    except ModuleNotFoundError:
        import sys
        import types
        rdkit = types.ModuleType('rdkit')
        chem = types.ModuleType('rdkit.Chem')
        chem.Descriptors = types.ModuleType('rdkit.Chem.Descriptors')
        chem.rdFingerprintGenerator = types.ModuleType('rdkit.Chem.rdFingerprintGenerator')
        rdkit.Chem = chem
        sys.modules.update({'rdkit': rdkit, 'rdkit.Chem': chem,
                            'rdkit.Chem.Descriptors': chem.Descriptors,
                            'rdkit.Chem.rdFingerprintGenerator': chem.rdFingerprintGenerator})


def test_emeraldbay_public_view_keeps_model_features_but_hides_outcomes():
    import sys
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / 'tracks/emeraldbay-chem'))
    _stub_missing_rdkit()
    from eb_data import DatasetPublicView

    class Dummy:
        n_genes = 2
        genes = ['G1', 'G2']
        singles = {}
        singles_by_drug = {}
        controls = {}
        drug_feats = {'A': [1.0]}
        drug_feat_dim = 1
        matched = [{'y': 1}]
        unmatched_dose = [{'y': 1}]
        means = None

        def estimate_single(self, *a, **k):
            return None

    view = DatasetPublicView(Dummy())
    assert view.drug_feats == {'A': [1.0]}
    assert view.drug_feat_dim == 1
    for hidden in ('matched', 'unmatched_dose', 'means'):
        assert not hasattr(view, hidden)


def test_combined_board_omits_historical_comparison():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    text = (root / 'tracks/combined_leaderboard.md').read_text(encoding='utf-8')
    assert 'Historical comparison' not in text
    assert '| growth | norman-expression | emeraldbay-chem | Combined |' in text
