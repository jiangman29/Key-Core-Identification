# Output files and field definitions

Paths below are relative to the configured project directory (`sub_project_dir`). Chinese file and column names are reproduced as written by the program.

## Step 2. Prepare patent triplets

`input/indata-spo.xlsx` contains the triplets for each patent record. The downstream scripts read `摘要spo_clean` as a JSON array of subject, action, and object triples.

## Step 3. Build the vocabulary and merge terms

| File in `output/sim/` | Contents |
| --- | --- |
| `voc.txt` | Vocabulary built from subject and object expressions. |
| `voc_bert_vector.npy` | BERT embedding matrix indexed by vocabulary ID. |
| `voc_raw2clean.json` | Dictionary mapping original expressions to cleaned vocabulary IDs. Loaded as `voc2id`. |
| `voc2RepresentativeWord_initial.json` | Candidate representative ID assigned to each vocabulary ID before similarity filtering. |
| `voc2RepresentativeWord.json` | Final representative ID for each vocabulary ID after similarity filtering. Loaded as `voc2RepresentativeWord`. |

## Step 4. Build the network and identify communities

### Network files

| File in `output/graph/` | Contents |
| --- | --- |
| `spoid2word.json` | Maps an ordered pair of representative subject and object IDs to a triplet string. When several triplets share a pair, the last string encountered is retained. |
| `representativeWord2spo.json` | Maps each representative term ID to its most frequently occurring incident subject–object pair. |
| `degreesOfNodes.json` | Counts occurrences of each node as an endpoint of a non-self edge, including repeated edges. |
| `subgraph_degrees.json` | Maps each cluster ID to its member node IDs and their weighted degrees within the undirected cluster subgraph. |

### Community assignments

| Variable | Meaning |
| --- | --- |
| `partition2nodes` | Cluster ID to member node IDs. Each node represents a vocabulary term after synonym mapping. |
| `rtokenIDs` | Representative term IDs for the subjects and objects in one patent record. |
| `ncol_list` | One entry per patent row, containing its distinct cluster IDs. Multiple IDs are separated by semicolons. The value `-1` indicates that no cluster was assigned. |
| `partition2patent` | Cluster ID to the list of patent row indices. Each row appears once per associated cluster. |

### Exported tables

- `output/专利-spo-子图.csv` contains the patent records and their cluster assignments in the `子图` column.
- `output/子图.csv` contains one row per cluster. Its fields are described below.

| Column | Meaning |
| --- | --- |
| `簇`, `簇密度` | Cluster ID and density. |
| `簇总链接强度`, `簇边数` | Sum of internal edge weights and number of internal edges. |
| `簇大小`, `簇节点` | Number of nodes and list of member node IDs. |
| `专利` | Indices of associated patent rows in the input data frame (zero-based in this implementation). |
| `代表节点` | Up to five nodes with the highest within-cluster weighted degrees. |
| `代表三元组id`, `代表三元组` | Selected subject–object ID pairs for the representative nodes and their corresponding triplet strings. |
| `三元组` | Distinct triplet strings obtained from the representative pair of each member node. |
