# SAO evaluation and patent-frequency comparison

Tested with Python 3.12. Run from this directory.

    python -m pip install -r requirements.txt
    python evaluate_sao.py sao_example.xlsx --out demo
    python compare_rankings.py ranking_input.xlsx --out rankings

## SAO evaluation

The example is synthetic. It demonstrates the input format only. To evaluate the study sample, replace sao_example.xlsx with the verified 50-record workbook. No patent abstracts are needed. Use the first sheet, one row per unique patent_ID. The four other columns are Structure_reference, Structure_prediction, Function_reference and Function_prediction. Each cell contains a JSON array of [subject, action, object] string arrays. Use [] for no relations. Blank cells are treated as empty. Invalid JSON raises an error. The script also recognizes the original Chinese labels in the study workbooks. Check the printed column names and annotation provenance before reporting results.

Within patent and category, join the three fields with one space, preserving case, order and duplicates. Use difflib.SequenceMatcher(None, prediction, reference).ratio() with Python defaults. Greedily accept pairs in descending score order, breaking ties by prediction index then reference index. Each item can be used once per threshold. Scores equal to the threshold qualify. TP counts accepted pairs, FP and FN count remaining predictions and references. Pool counts before computing precision, recall and F1. Undefined ratios are reported as zero. pairs.csv uses zero-based positions. sao_metrics.csv reports both thresholds. Whole-string agreement does not establish semantic correctness. Sampling, positioning and classification are outside this script.

## Ranking comparison

ranking_input.xlsx contains only the three numerical fields from the two Appendix 2 sheets Key-Core_Structure and Key-Core_Function. The full Appendix 2 workbook also works. Use Cluster_ID, Patents_Number and KC-Score. Scores are read as stored. No filtering or score reconstruction is performed.

Spearman correlation is the Pearson correlation of descending average ranks. For exactly 50 clusters per list, break ties by ascending numeric cluster ID. Divide the intersection size by 50. Also report the sizes and intersection obtained with average rank at most 50, which may include extra tied clusters. See ranking_comparison.csv and the two cluster-level rank files.
