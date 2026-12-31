# Opal-Bench combined score specification

## Formula

    Opal-Bench Combined Score = (growth * norman-expression * emeraldbay-chem) ** (1 / 3)

Each track index is an MSE-ratio score where higher is better. An equally weighted geometric mean preserves multiplicative symmetry across tracks and prevents a high-magnitude track from dominating the headline figure.

A blended number can hide a weak track. The three per-track scores remain the primary result and must always be displayed alongside the combined score.

## Official track sources (all sealed blind holdouts)

- `growth`: `tracks/growth-blind/leaderboard.json` (`sealed` table, `growth_blind_score`). Anchor: uncalibrated `MID = 100.00`. Fresh 3-way disjoint sealed holdout (4 held-out open-licence screens `SPIDR25`, `CHYMERA20`, `SLC25`, `TANG22`; 0 lab overlap, 0 gene overlap, 0 pair-key overlap; all entrants refitted from scratch on the 96,978-pair gene-purged training set).
- `norman-expression`: `tracks/norman-expression/leaderboard.json` (`holdout` table, `holdout_fewshot.norman_score`). Anchor: `ADD = 100.00`.
- `emeraldbay-chem`: `tracks/emeraldbay-chem/leaderboard.json` (`sealed` table, `sealed_score`). Anchor: `ADD = 100.00`.

Note on anchors: `ADD` does not equal 100.00 on the combined score because `growth-blind` anchors on uncalibrated `MID = 100.00` and scores calibrated `ADD + k-shot` (132.716), whereas `norman-expression` and `emeraldbay-chem` anchor on `ADD = 100.00`.

## Eligibility, ranking, and missing tracks

- An entrant receives an official `combined_score` and `rank` only when it has a sealed blind holdout score on all three tracks.
- Missing tracks are displayed as an em dash (`—`) and never imputed.
- Entrants are ranked by `combined_score` descending (ties by model name).

## Historical post-hoc reference

Opal v2's earlier post-hoc growth figure (`157.446`, commit `89583b1`, removed from the legacy growth post-hoc table in commit `fa6cddc`) is preserved separately under `historical` with `historical_combined_score = 215.485`, `combined_score = null`, and no rank. The legacy growth leaderboard files under `leaderboard/` remain unchanged.
