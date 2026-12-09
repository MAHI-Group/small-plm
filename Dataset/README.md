# Dataset files

This folder contains the processed data and feature tables used by the protein prediction experiments. Files are grouped by task, with shared UniProt features in a separate folder.

## Localization

The localization task predicts whether a protein is membrane-bound or soluble, using the PEER/DeepLoc task data.

- `final_dataset_with_all_go_annotations.csv` — localization dataset with GO annotations.
- `biophysical_features_8097 (1).csv` — biophysical descriptors for the localization protein set.

## Enzyme Commission (EC) prediction

EC prediction assigns enzyme-function labels to protein chains.

- `ec_dataset_with_uniprot.csv` — EC dataset with UniProt accessions.
- `go_terms_ec.csv` — GO annotation table associated with the EC dataset.
- `biophysical_features_ec.csv` — biophysical descriptors for EC dataset sequences.

## Protein abundance

The abundance task uses human whole-organism abundance values from PaxDb.

- `abundance_with_sequences_full_split.csv` — abundance records with sequences and split assignments.
- `go_terms_abundance.csv` — GO annotation table associated with the abundance dataset.
- `biophysical_features_abundance.csv` — biophysical descriptors for abundance dataset sequences.

## Secondary-structure prediction

This task predicts a structural label for each residue. The data are based on NetSurfP-2.0 files provided with TAPE and PEER.

- `secondary_structure_with_uniprot.csv` — secondary-structure data with UniProt accessions.
- `go_terms_secondary_structure.csv` — GO annotation table associated with the secondary-structure dataset.
- `biophysical_features_secondary_structure.csv` — biophysical descriptors for secondary-structure sequences.

## Shared UniProt features

- `uniprot_features_master (1).csv` — UniProt-derived sequence-feature table shared across task datasets.

## Notes

Use the final, task-specific files referenced by the experiment notebook. The notebook and its run log are the source for exact preprocessing, split assignments, feature handling, and settings; do not infer these details from filenames alone.

Source datasets remain subject to their original access and reuse terms. Check the relevant source documentation before redistributing them.