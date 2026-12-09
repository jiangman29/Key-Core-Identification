import re
import pandas as pd
from tqdm import tqdm

def isneed(cell):
    text = str(cell).strip()
    if text == "nan" or len(text) < 10:
        return False
    return True

def copy_filter(inf, outf, config):
    """step1"""

    print(f"inf: {inf}")
    print(f"outf: {outf}")

    df = pd.read_excel(inf)

    print("处理前：", len(df))


    isens = []
    for ind in tqdm(range(df.shape[0])):
        cell = df.loc[ind, config.abs_filedname] 
        cell = re.sub("[^\S\n\t]", " ", cell)
        cell = ''.join(c for c in cell if c.isprintable())
        df.loc[ind, config.abs_filedname] = cell
        isen = isneed(cell, )
        isens.append(isen)
    df["check"] = isens

    df  = df[df["check"]]
    df = df.drop('check', axis=1)
    df["序号"] = list(range(0, len(df)))
    print("处理后：", len(df))
    df.to_excel(outf, index=False)