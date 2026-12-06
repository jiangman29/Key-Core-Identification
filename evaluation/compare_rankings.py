"""Compare KC scores with patent counts separately in each Appendix 2 sheet."""
import argparse
from pathlib import Path
import pandas as pd


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('workbook')
    ap.add_argument('--out', type=Path, default=Path('results'))
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    summary = []
    for cat in ('Structure', 'Function'):
        df = pd.read_excel(args.workbook, sheet_name='Key-Core_'+cat)
        df.columns = df.columns.str.strip()
        d = df[['Cluster_ID','Patents_Number','KC-Score']].copy()
        d['Cluster_ID'] = pd.to_numeric(d.Cluster_ID.astype(str).str.replace('^[SF]', '', regex=True))
        if d.isna().any().any() or d.Cluster_ID.duplicated().any() or len(d)<50:
            raise ValueError(f'Check {cat} IDs, missing values and sample size')
        for col, name in [('Patents_Number','frequency'), ('KC-Score','kc')]:
            d[col] = pd.to_numeric(d[col])
            d[name+'_rank'] = d[col].rank(ascending=False,method='average')
            top = d.sort_values([col,'Cluster_ID'],ascending=[False,True]).head(50)
            d[name+'_top50'] = d.index.isin(top.index)
        overlap = int((d.frequency_top50 & d.kc_top50).sum())
        a, b = d.frequency_rank <= 50, d.kc_rank <= 50
        summary.append(dict(category=cat,clusters=len(d),
            spearman=d.frequency_rank.corr(d.kc_rank),top50_overlap=overlap,
            overlap_fraction=overlap/50,frequency_avg_rank_le50=int(a.sum()),
            kc_avg_rank_le50=int(b.sum()),avg_rank_intersection=int((a & b).sum())))
        d.to_csv(args.out/(cat+'_ranks.csv'),index=False)
    results = pd.DataFrame(summary)
    print(results.to_string(index=False))
    results.to_csv(args.out/'ranking_comparison.csv',index=False)


if __name__ == '__main__':
    main()
