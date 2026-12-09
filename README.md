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

## Steps to Reproduce the Experiments

The notebooks in this repository provide the workflows for reproducing the experiments described in the study. Each notebook corresponds to a particular prediction task and sequence representation. The notebooks are designed primarily for Kaggle Notebooks, although they can also be adapted for Google Colab with minor modifications.

### 1. Choose the appropriate notebook

The repository contains separate notebooks for different prediction tasks and sequence representations.

| Prediction task | Notebook | Sequence representation |
|---|---|---|
| Subcellular localisation | `hierarchial-generalized-model-v2-2-pl-5_Notebook.ipynb` | K-mer |
| EC number prediction | `hierarchial-generalized-model-v2-for-ec-kmer_Notebook.ipynb` | K-mer |
| EC ablation experiments | `hierarchial-generalized-model-v2-for-ec-ablation_Notebook.ipynb` | ESM-2 |
| Protein abundance | `hierarchial-generalized-model-v2-for-protein-abundance_Notebook.ipynb` | ESM-2 |
| Protein abundance | `hierarchialgeneralizedmodelv2forproteinabund-kmer_Notebook.ipynb` | K-mer |
| Secondary structure prediction | `final-hierarchial-generalized-model-v2-ssp-kmer_Notebook.ipynb` | K-mer |
| Secondary structure ablation experiments | `final-hierarchial-generalized-model-v2-for-ssp-ablation_Notebook.ipynb` | ESM-2 |

Each notebook is an independent workflow. You only need to run the notebook corresponding to the experiment you want to reproduce.

### 2. Set up the execution environment

**Recommended environment: Kaggle Notebooks**

Kaggle is the recommended environment because the notebooks are primarily configured around its directory structure:

- `/kaggle/input/` — read-only directory containing datasets and resources attached to the notebook.
- `/kaggle/working/` — writable directory used for generated files, model checkpoints, logs, and outputs.

Before running a notebook:

1. Open the corresponding notebook in Kaggle.
2. Attach the task-specific dataset files and feature tables.
3. Attach the corresponding precomputed GO hierarchy resources provided in this repository.
4. Enable GPU acceleration when available.
5. Verify that the required files are accessible.
6. Execute the notebook cells in their intended order.

The notebooks include file-discovery logic to locate and load several required resources. Files may be searched for recursively within the Kaggle input directory, so they do not necessarily need to be placed directly in its root.

**Using Google Colab**

The notebooks can also be adapted for Google Colab. The main changes involve making the input datasets and hierarchy resources accessible through Google Drive or the Colab filesystem.

To run a notebook in Colab:

1. Mount Google Drive if the datasets and hierarchy resources are stored there.
2. Update the dataset paths in the configuration and dataset-loading sections.
3. Update the hierarchy resource paths in **Section I**, where the GO graph files and protein-to-GO mappings are located and loaded.
4. Replace other hardcoded Kaggle input paths (`/kaggle/input/`) with their corresponding Colab or Google Drive paths.
5. Update output and checkpoint directories wherever `/kaggle/working/` is used.

The model architecture and experimental workflow do not need to be redesigned. These modifications are primarily related to file locations and resource loading.

### 3. Attach the required datasets and feature tables

Each notebook requires its corresponding task-specific master dataset and, depending on the experiment, additional feature tables.

The datasets used in this study are:

**Subcellular localisation**

- `final_dataset_with_all_go_annotations_8035.csv`
- `combined_uniprot_biophysical_master(UniProt Features).csv`
- `combined_uniprot_biophysical_master(Biophysical Features).csv`
- `go_full_name_lookup_FIXED_8035.csv`

The localisation workflow uses the GO annotations, UniProt sequence features, and biophysical descriptors to prepare the master dataset.

**EC number prediction**

- `ec_final_combined_filtered.csv`

**Protein abundance**

- `abundance_final_combined.csv`
- `go_full_name_lookup_FIXED_8035.csv`

**Secondary structure prediction**

- `secondary_structure_final_combined.csv`

The corresponding datasets and feature tables are available in the `Dataset/` directory. Refer to [`Dataset/README.md`](Dataset/README.md) for further information about their organisation.

For exact reproduction, also attach the corresponding precomputed GO hierarchy resources described in the next section.

### 4. Check the experiment configuration

The experiment settings are defined near the beginning of each notebook, generally in **Section B**.

The configuration controls the task, active sequence representation, biological feature branches, model settings, training parameters, and output locations.

Depending on the notebook, the available experiment configurations include:

**ESM-2 configurations**

- `esm` — sequence representation only.
- `esm_go` — sequence representation combined with the GO hierarchy.
- `full` — sequence representation combined with the GO hierarchy and the additional biological feature branches.

**K-mer configurations**

- `kmer` — K-mer sequence representation only.
- `kmer_go` — K-mer representation combined with the GO hierarchy.
- `kmer_full` — K-mer representation combined with the GO hierarchy and the additional biological feature branches.

The exact available configurations vary by task and notebook. The default configuration is set for the intended experiment. If you want to reproduce the reported results, retain the original settings rather than changing the configuration.

For secondary structure prediction, the benchmark selection is also controlled through the notebook configuration. The available benchmark options include `CB513`, `TS115`, and `CASP12`. Select the benchmark corresponding to the experiment you intend to reproduce.

### 5. Verify the input paths and execute the notebook

Before training, execute the dataset-loading and resource-validation sections.

These sections locate and load the master dataset, GO hierarchy, node features, protein mappings, and other biological features required by the selected configuration.

Pay particular attention to **Section I**, which handles hierarchy resource loading.

If a required resource cannot be found, check that:

- The correct task-specific files have been attached.
- The filenames match those expected by the notebook.
- The files are accessible under the notebook's input directory.
- The correct hierarchy resources have been selected for the prediction task.

Once the inputs and configuration have been checked, execute the notebook cells sequentially, starting from the first cell.

The notebooks are organised into sections that progressively prepare the data, construct the model, and perform the experiments.

The general workflow is:

1. **Imports and configuration:** load the required libraries, set random seeds, select the computation device, and define the experiment settings.
2. **Dataset preparation and validation:** load the task dataset, inspect its contents, validate the required columns, and prepare the training, validation, and test data.
3. **Feature preparation:** process protein sequences, GO information, UniProt features, and biophysical descriptors as required by the selected experiment.
4. **Hierarchy resource loading:** load the GO graph, node features, and protein-to-GO mappings.
5. **Model construction:** initialise the sequence encoder, biological feature encoders, fusion mechanism, and task-specific prediction head.
6. **Training and validation:** train the model and evaluate it on the validation data.
7. **Checkpoint selection:** select or restore the model checkpoint according to the selection procedure implemented in the notebook.
8. **Testing and evaluation:** evaluate the selected model and calculate the task-specific performance metrics.
9. **Additional analyses:** execute the relevant ablation, prediction analysis, interpretation, and visualisation sections where included.

The notebooks also contain diagnostic and validation cells between the main sections. These check dataset integrity, tensor dimensions, feature alignment, graph structure, and model inputs before the corresponding stages proceed.

For reliable reproduction, execute all cells in order rather than skipping intermediate diagnostic sections. If the runtime is restarted, execute the notebook again from the beginning so that all required variables, datasets, mappings, and model components are reconstructed.

### 6. Locate checkpoints and experiment outputs

The notebooks save model checkpoints and generated results to their configured output directories.

In Kaggle, these are generally written under `/kaggle/working/`.

Depending on the experiment, outputs may include:

- Trained model checkpoints.
- Training and validation histories.
- Test predictions.
- Classification and regression metrics.
- Per-label evaluation tables.
- Ablation results.
- Feature importance and interpretation outputs.
- Figures and data used to generate them.

The exact output filenames and directories are documented in the corresponding notebook sections.

The `Logs/` directory contains the corresponding experiment records and run outputs where provided. These can be used to inspect the experimental settings and compare reproduced results with the reported runs.

**Important:** Kaggle's `/kaggle/working/` directory is temporary to the notebook session. Download or save generated checkpoints and results to persistent storage before the session ends if you need to retain them.

### 7. Reproducing a specific experiment

For a direct reproduction of an experiment reported in the paper:

1. Identify the prediction task and sequence representation configuration reported in the paper.
2. Open the corresponding notebook from [`notebooks/`](notebooks/).
3. Attach the appropriate task-specific dataset and feature tables.
4. Attach the corresponding precomputed GO hierarchy resources supplied in this repository.
5. Retain the original experiment configuration, random seed, benchmark, and other settings used for the reported run.
6. Execute the notebook from the beginning through the training and evaluation sections.
7. Compare the generated metrics and outputs with the corresponding experiment records in [`Logs/`](Logs/).

If you are exploring a different configuration, change only the relevant configuration settings and maintain a record of the changes. This helps distinguish the original reported experiments from newly conducted runs.

Model checkpoints and large result archives may be stored separately from the notebook files. Consult the relevant experiment records and repository documentation for their availability.

---

## Understanding the GO hierarchy resources

The Gene Ontology (GO) provides a structured vocabulary for describing protein functions, biological processes, and cellular components. GO terms are connected through hierarchical relationships, forming a graph that represents relationships between biological concepts.

In this project, we represent GO information as a graph and use a graph encoder to learn representations of GO terms. Protein-to-GO mappings connect individual proteins to their associated GO terms, allowing the model to incorporate biological knowledge alongside sequence-derived representations.

The GO hierarchy resources required by the model include:

- **GO graph structure:** represents GO terms and their relationships through graph nodes and edges.
- **Node features:** numerical representations associated with the graph nodes.
- **Protein-to-GO mappings:** connect proteins to their corresponding GO annotations.
- **Index mappings:** maintain consistent indexing between proteins, GO terms, and graph nodes.

### Using the framework with a new dataset

If you want to apply this framework to your own protein dataset, you will need to construct the corresponding GO hierarchy resources for that dataset. The precomputed resources supplied in this repository are specific to the datasets and GO annotations used in our experiments and should not be reused blindly with unrelated datasets.

The general workflow for creating these resources is:

1. **Obtain GO annotations:** collect the GO annotations associated with the proteins in your dataset.
2. **Obtain the GO ontology:** acquire the Gene Ontology structure, including the relevant terms and their relationships.
3. **Build the GO graph:** construct the graph using the GO terms and their hierarchical relationships.
4. **Generate node features:** prepare the numerical features required by the graph encoder.
5. **Create protein-to-GO mappings:** associate each protein with its corresponding GO terms.
6. **Generate index mappings:** create consistent mappings between GO terms, proteins, and graph node indices.
7. **Validate the resources:** ensure that the graph structure, node features, mappings, and dataset identifiers are consistent with one another and compatible with the model's expected input format.

The resulting hierarchy resources must be available before running the model's graph-loading and training sections.

### Precomputed GO hierarchy resources used in this study

For reproducing the experiments reported in our study, the required GO hierarchy resources have already been generated and are provided in the repository.

**You do not need to construct the GO graph or regenerate its mappings when reproducing our experiments using the supplied datasets and configurations.** Attach the corresponding precomputed hierarchy resources along with the task-specific datasets to your notebook.

The hierarchy resources are task-specific. Use the resources corresponding to the prediction task rather than mixing files across tasks.

The following are the precomputed resources used in our experiments.

**Subcellular localisation**

- `heterogeneous_edge_index_comb_new_v3.pt`
- `heterogeneous_node_features_comb_new_v3.pt`
- `protein_go_mapping_comb_new_v3.pkl`
- `protein_node_mapping_comb_new_v3.pkl`
- `go_to_idx_comb_new_v3.pkl`
- `unmapped_go_terms_comb_new_v3.pkl`

**EC number prediction**

- `heterogeneous_edge_index_EC.pt`
- `heterogeneous_node_features_EC.pt`
- `protein_go_mapping_EC.pkl`
- `protein_node_mapping_EC.pkl`
- `go_to_idx_EC.pkl`
- `idx_to_go_EC.pkl`

**Protein abundance**

- `edge_index_abundance.pt`
- `node_features_abundance.pt`
- `protein_go_mapping_abundance.pkl`
- `protein_node_mapping_abundance.pkl`
- `protein_term_mapping_abundance.pkl`
- `go_to_idx_abundance.pkl`
- `idx_to_go_abundance.pkl`

**Secondary structure prediction**

- `edge_index_SSP.pt`
- `node_features_SSP.pt`
- `protein_go_mapping_SSP.pkl`
- `protein_node_mapping_SSP.pkl`
- `protein_term_mapping_SSP.pkl`
- `go_to_idx_SSP.pkl`
- `idx_to_go_SSP.pkl`

These files contain the graph structures, node features, and mappings required by the corresponding experiments. The notebooks load these resources during execution.

## Data provenance

The task datasets are based on their respective source resources, including PEER/DeepLoc, GearNet/Enzyme Commission, PaxDb, and TAPE/PEER secondary-structure data. Each task's files and notes should be consulted for the applicable processing and split details. Please check the source dataset terms before redistributing data.

## Citation

Citation details will be added when the paper's publication information is available.

[Additional project materials](https://drive.google.com/drive/folders/1W2upYMMdyJzFwG5TIpifwDs5MSFlnfDf?usp=drive_link).

## Data provenance

The task datasets are based on their respective source resources, including PEER/DeepLoc, GearNet/Enzyme Commission, PaxDb, and TAPE/PEER secondary-structure data. Each task’s files and notes should be consulted for the applicable processing and split details. Please check the source dataset terms before redistributing data.

## Citation

Citation details will be added when the paper’s publication information is available. [click here](https://drive.google.com/drive/folders/1W2upYMMdyJzFwG5TIpifwDs5MSFlnfDf?usp=drive_link).
