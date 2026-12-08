# Dataset files

This directory contains the processed datasets and supporting feature tables for the protein prediction tasks in this study. Keep each task’s final table with its task-specific annotations, features, and split information.

## Localization

Binary prediction of whether a protein is membrane-bound or soluble, using the PEER/DeepLoc task data.

Files:
- `final_dataset_with_all_go_annotations.csv` — localization dataset with GO annotations.
- `biophysical_features_8097 (1).csv` — localization biophysical feature table.

## Enzyme Commission (EC) prediction

Protein enzyme-function prediction using EC labels.

Files:
- `ec_dataset_with_uniprot.csv` — EC dataset with UniProt accessions.
- `ec_vocabulary.txt` — EC label vocabulary.
- `go_terms_ec.csv` — GO annotations for EC dataset accessions.
- `biophysical_features_ec.csv` — EC biophysical feature table.

## Protein abundance

Human protein-abundance data from the integrated whole-organism PaxDb dataset.

Files:
- `abundance_with_sequences_full_split.csv` — abundance dataset with sequences and split assignments.
- `go_terms_abundance.csv` — GO annotations for abundance dataset accessions.
- `biophysical_features_abundance.csv` — abundance biophysical feature table.

## Secondary-structure prediction

Residue-level secondary-structure labels from the NetSurfP-2.0 data provided with TAPE and PEER.

Files:
- `secondary_structure_with_uniprot.csv` — secondary-structure dataset with UniProt accessions.
- `go_terms_secondary_structure.csv` — GO annotations for secondary-structure dataset accessions.
- `biophysical_features_secondary_structure.csv` — secondary-structure biophysical feature table.

## Shared UniProt features

- `uniprot_features_master (1).csv` — UniProt feature table shared across task datasets.

## Notes

Use the final split and feature files referenced by the experiment notebooks. Earlier intermediate versions and alternative dataset variants are not included unless a notebook specifically requires them. Consult the source dataset documentation for data provenance and reuse terms.
