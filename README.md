# What Does Domain Knowledge Add to a Small Protein Language Model?

This repository contains the data files, notebooks, and experiment records for a study of how biological knowledge and protein features affect protein prediction with a small protein language model.

Protein language models learn representations from amino acid sequences. Many useful facts about proteins are recorded separately: the Gene Ontology (GO) describes biological processes, molecular functions, and cellular components, while UniProt records features such as transmembrane regions and signal peptides. This study evaluates ways to combine sequence representations with these sources of information.

## Study overview

The experiments cover four prediction tasks:

- **Subcellular localization:** classify proteins as membrane-bound or soluble.
- **Enzyme Commission prediction:** predict enzyme function labels.
- **Protein abundance:** predict protein abundance.
- **Secondary-structure prediction:** predict residue-level structural labels.

The model has a sequence branch and branches for biological knowledge and protein features. Their representations are combined for prediction. The repository includes the task datasets and feature tables, notebooks, and run logs.

## Model overview

```mermaid
flowchart LR
    S["Protein sequence"] --> E["ESM-2 or k-mer encoder"]
    G["GO terms and relationships"] --> GG["GO graph encoder"]
    B["Biophysical descriptors"] --> BE["Feature encoder"]
    U["UniProt sequence features"] --> UE["Feature encoder"]

    E --> C["Combine representations"]
    GG --> C
    BE --> C
    UE --> C
    C --> H["Prediction head"]
    H --> T["Localization · EC function<br/>Abundance · Secondary structure"]
```

The branches used vary by experiment and task. Consult the corresponding notebook and paper description for the exact configuration.


![Overview of the model and experiment configurations](assets/model_overview.png)

*The model encodes protein sequence, GO graph, biophysical descriptors, and UniProt features in separate branches. Their representations are concatenated and passed to a prediction head. The configuration panel shows which branches are used for each experiment.*
## Repository layout

- [`Dataset/`](Dataset/) — task datasets, annotations, splits, and feature tables. See [`Dataset/README.md`](Dataset/README.md) for a guide to the files.
- [`Notebooks/`](Notebooks/) — notebooks used for data preparation and experiments.
- [`Logs/`](Logs/) — experiment logs and run records.
- `symbolic_annotations_no_ambiguity.csv` — symbolic annotations with ambiguous entries removed, as described in the associated workflow.

## Reproducing an experiment

1. Open the notebook for the task and experiment you want to reproduce.
2. Check the notebook for required input files, paths, package versions, and settings.
3. Make the required dataset files available at those paths.
4. Run the notebook cells in order.
5. Compare the run settings and outputs with the corresponding files in `Logs/`.

Model checkpoints and large result archives may be stored outside this repository. Use the links or instructions documented with the relevant experiment when available.

## Data provenance

The task datasets are based on their respective source resources, including PEER/DeepLoc, GearNet/Enzyme Commission, PaxDb, and TAPE/PEER secondary-structure data. Each task’s files and notes should be consulted for the applicable processing and split details. Please check the source dataset terms before redistributing data.

## Citation

Citation details will be added when the paper’s publication information is available. [click here](https://drive.google.com/drive/folders/1W2upYMMdyJzFwG5TIpifwDs5MSFlnfDf?usp=drive_link).
