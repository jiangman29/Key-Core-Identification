# Patent SAO analysis workflow

This pipeline processes subject–action–object (SAO) triplets, normalizes subject and object terms, groups the resulting network nodes into technology clusters, and calculates cluster scores. The code uses `spo` (subject–predicate–object) in file names and column names. Keep these names when preparing input files.

## Configure the input

Select the English patent configuration for Derwent records and set `LANG` to `"en"`. Set `user_indata_path` to the input workbook. If the workflow uses a custom vocabulary, check the file names in `user_word_path` and `word_path`. Paths to intermediate files are relative to `sub_project_dir`.

| Input field | Use |
| --- | --- |
| `摘要spo` | Abstract triplets in the English input workbook. |
| `摘要spo_clean` | Cleaned triplets used to build the vocabulary and network. |
| `关键词` | Keywords in Chinese input when using a custom vocabulary. |

## Run the analysis stages in order

1. **Prepare triplets.** For English records, use `clean_spo_en(config)` from `spo_en`. The Chinese workflow uses `generate_spo(config)` from `spo_chinese`. In `input/indata-spo.xlsx`, check the cleaned triplet column. Replace cells containing the literal placeholder `['None']` with `[]` so they can be read as empty JSON arrays. Keep those rows in place.
2. **Build the vocabulary and embeddings.** Run `build_voc(config)` in `voc`, followed by `generate_bert_vector(config)` in `vector_by_bert`. If your source uses a different column name, check the workbook path and header mapping in the optional `rename_xlsx_fields()` helper before using it.
3. **Merge terms.** Run `build_voc2RepresentativeWord(config)` in `kmeans_merge_synonyms`. It uses K-means to assign candidate representative terms, then applies the configured cosine similarity threshold.
4. **Build the network and identify communities.** Run `build_net(config)` in `build_graph` to construct the network and export the patent and cluster tables.
5. **Calculate cluster scores and summary tables.** Run `post_out.exec_all(config)`. Check that the input headers used in `cu_patentAvg_info` match the workbook. This stage calculates patent statistics for each cluster, scores the clusters, and builds cluster-by-patent and cluster-by-year matrices.

See the [output file reference](OUTPUT_FILES.md) for field definitions and file locations.
