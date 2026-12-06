"""Evaluate ordered SAO strings within each record and category."""
import argparse
import json
from difflib import SequenceMatcher
from pathlib import Path
import pandas as pd


def parse(value, location):
    if pd.isna(value):
        return []
    try:
        items = json.loads(value)
    except ValueError as exc:
        raise ValueError(f"{location}: {exc}") from exc
    if not isinstance(items, list) or not all(
        isinstance(t, list) and len(t) == 3 and all(isinstance(x, str) for x in t)
        for t in items
    ):
        raise ValueError(f"{location}: expected a JSON array of string triples")
    return [" ".join(t) for t in items]


def match(pred, ref, threshold):
    candidates = sorted(
        (-SequenceMatcher(None, p, r).ratio(), i, j)
        for i, p in enumerate(pred) for j, r in enumerate(ref)
    )
    used_p, used_r = set(), set()
    for neg, i, j in candidates:
        if -neg < threshold:
            break
        if i not in used_p and j not in used_r:
            used_p.add(i)
            used_r.add(j)
            yield "TP", i, j, -neg
    for i in range(len(pred)):
        if i not in used_p:
            yield "FP", i, None, None
    for j in range(len(ref)):
        if j not in used_r:
            yield "FN", None, j, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("workbook")
    ap.add_argument("--out", type=Path, default=Path("results"))
    args = ap.parse_args()
    df = pd.read_excel(args.workbook)
    if df.patent_ID.isna().any() or df.patent_ID.duplicated().any():
        raise ValueError("Expected one row per unique patent_ID")
    summary, details = [], []
    for cat, cn in [('Structure','结构'), ('Function','功能')]:
        ref = next((k for k in [cat+'_reference',cn+'SAO（标注）',cn+'SAO（程序纠错复核）'] if k in df), None)
        pred = cat+'_prediction' if cat+'_prediction' in df else '原程序_'+cn+'SAO'
        if ref is None or pred not in df:
            raise ValueError(f"Missing {cat} columns")
        print(cat, ref, pred, len(df))
        for threshold in (0.8, 0.9):
            counts = dict(TP=0, FP=0, FN=0)
            for pid, p, r in df[['patent_ID',pred,ref]].itertuples(index=False,name=None):
                ps = parse(p, f"{pid} {pred}")
                rs = parse(r, f"{pid} {ref}")
                for label, i, j, score in match(ps,rs,threshold):
                    counts[label] += 1
                    details.append([pid,cat,threshold,label,i,j,score])
            t,f,n = counts.values()
            summary.append(dict(category=cat,threshold=threshold,**counts,
                precision=t/(t+f or 1), recall=t/(t+n or 1), F1=2*t/(2*t+f+n or 1)))
    args.out.mkdir(parents=True,exist_ok=True)
    result = pd.DataFrame(summary)
    print(result.round(4).to_string(index=False))
    result.to_csv(args.out/'sao_metrics.csv',index=False)
    pd.DataFrame(details,columns=['patent_ID','category','threshold','status','prediction_index','reference_index','similarity']).to_csv(args.out/'pairs.csv',index=False)


if __name__ == '__main__':
    main()
