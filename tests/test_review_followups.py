# SPDX-License-Identifier: GPL-3.0-only


def test_emeraldbay_public_view_keeps_model_features_but_hides_outcomes():
    import sys
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / 'tracks/emeraldbay-chem'))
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


def test_historical_growth_column_heading_is_neutral():
    from pathlib import Path
    root = Path(__file__).resolve().parents[1]
    text = (root / 'tracks/combined_leaderboard.md').read_text(encoding='utf-8')
    assert '| Growth score | norman-expression | emeraldbay-chem | Combined | Historical comparison |' in text
