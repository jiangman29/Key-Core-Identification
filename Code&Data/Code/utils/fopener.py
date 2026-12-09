import os
import json

"""read"""
def text_open(inf):
    # 打开文件，指定文件路径和打开模式
    with open(inf, 'r', encoding="utf8") as fr:
        # 使用'with'语句块内的文件对象进行文件读取操作
        content = [l.strip() for l in fr] # 总条数时248
    return content

def jsonl_open(inf):
    # 打开文件，指定文件路径和打开模式
    with open(inf, 'r', encoding="utf8") as fr:
        # 使用'with'语句块内的文件对象进行文件读取操作
        content = [json.loads(l) for l in fr] # 总条数时248
    return content

def json_open(inf):
    # 打开文件，指定文件路径和打开模式
    with open(inf, 'r', encoding="utf8") as fr:
        # 使用'with'语句块内的文件对象进行文件读取操作
        content = json.loads(fr.read())
    return content

"""write"""
def text_open_write(inf,content:str):
    # 判断文件夹是否存在
    inf = os.path.abspath(inf)
    saveDir = os.path.dirname(inf)
    os.makedirs(saveDir, exist_ok=True)
    # 打开文件，指定文件路径和打开模式
    with open(inf, 'w', encoding="utf8") as fw:
        # 使用'with'语句块内的文件对象进行文件读取操作
        fw.write(content)


def json_open_write(inf, content:dict):
    # 判断文件夹是否存在
    inf = os.path.abspath(inf)
    saveDir = os.path.dirname(inf)
    os.makedirs(saveDir, exist_ok=True)
    # 打开文件，指定文件路径和打开模式
    with open(inf, 'w', encoding="utf8") as fw:
        # 使用'with'语句块内的文件对象进行文件读取操作
        fw.write(json.dumps(content, ensure_ascii=False))

def jsonl_open_write(inf, content:list):
    # 判断文件夹是否存在
    inf = os.path.abspath(inf)
    saveDir = os.path.dirname(inf)
    os.makedirs(saveDir, exist_ok=True)
    # 打开文件，指定文件路径和打开模式
    with open(inf, 'w', encoding="utf8") as fw:
        # 使用'with'语句块内的文件对象进行文件读取操作
        fw.write("\n".join(json.dumps(l, ensure_ascii=False) for l in content))
    