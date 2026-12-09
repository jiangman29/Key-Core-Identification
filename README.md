# Identifying key core technologies in biosensor patents

This repository provides the code, derived data, and supplementary analyses for a study of 24,073 biosensor patent records covering 1 July 2004 to 30 June 2024. The study extracts subject–action–object (SAO) triplets from patent abstracts and builds separate networks for technology structures and functions. It ranks clusters in each network using the KC-Score, which combines criticality, centrality, and cohesiveness. The rankings highlight candidate technologies for further investigation. Links between structure and function clusters indicate that they occur in the same patent records.

## Repository contents

| Resource | What it contains |
| --- | --- |
| [Code & Data](./Code%26Data/) | Analysis code, configuration files, and example input data for SAO processing, term normalization, network construction, community detection, and KC-Score calculation. |
| [Evaluation](./evaluation/) | Scripts for comparing predicted SAO triplets with reference annotations and for comparing KC-Score rankings with rankings based on patent frequency. |
| [Appendix 1](./Appendix%201_Cluster.xlsx) | Cluster data before screening, covering 3,091 structure clusters and 2,885 function clusters. |
| [Appendix 2](./Appendix_2_KC_Tech.xlsx) | Separate worksheets for the 337 structure clusters and 334 function clusters retained after screening. The tables report cluster IDs, SAO expressions, patent counts, node counts, internal edge weights, raw and normalized indicator values, KC-Scores, and ranks. The study uses the 50 highest-ranked clusters in each network for its key core technology analysis. |
| Appendix 3 | Cluster assignments and representative SAO triplets for the example patents discussed in Section 4.2.3. |
| Supplementary Note 1 | Sensitivity analyses for synonym mapping, community detection, indicator weighting, and patent-count screening. |
| Supplementary Note 2 | SAO annotation guidelines, identifiers for the 50 sampled patent records, matching criteria, and extraction evaluation results. |

## Using the materials

Start with **Appendix 2** to inspect the rankings. Read each cluster ID together with its network label (for example, S9 for a structure cluster and F43 for a function cluster). To examine a specific structure–function association, use **Appendix 3** to identify the example patent and inspect its assigned clusters and extracted triplets. For the evaluation scripts and their input formats, see the [evaluation directory](./evaluation/).

## Source data

The original records were retrieved from the Derwent Innovations Index (DII) under institutional access. Redistribution of the original Derwent records is subject to licensing restrictions. Researchers with licensed access can use the search strategy in Section 3.1 of the manuscript to retrieve the source records. The example input illustrates the expected fields, and patent publication numbers can be used to look up individual records.
