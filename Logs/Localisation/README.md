# Localisation Logs

This directory contains training logs, evaluation outputs, and experimental records for the protein subcellular localisation task.

## UniProt-features-only baseline (three seeds)

A random forest classifier was evaluated using the fixed train/validation/test split and 10 numeric UniProt-derived features. Sequence and direct localisation/transmembrane fields were excluded. The model was fitted on the training split; the test split was used only for final evaluation.

Seeds: 42, 7, and 999  
Test set: 1,613 proteins  
Reported values: mean ± sample standard deviation across the three seeds

| Metric | Test result |
|---|---:|
| Accuracy | 0.6264 ± 0.0020 |
| Balanced accuracy | 0.6085 ± 0.0020 |
| Macro F1 | 0.6091 ± 0.0020 |

Per-seed validation and test metrics are in [`uniprot_numeric_only_seed_results.csv`](uniprot_numeric_only_seed_results.csv).
