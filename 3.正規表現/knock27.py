# 27. 内部リンクの除去

import gzip
import json
import re

# 入力
filename = "jawiki-country.json.gz"
title = "イギリス"

# 処理（gzipを開いて1行ずつJSONとして読み、タイトルが一致する記事の本文を取り出す）
with gzip.open(filename, "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        if article["title"] == title:
            text = article["text"]
            break

lines = text.split("\n")
info = {}
in_template = False
key = ""
for line in lines:
    if line.startswith("{{基礎情報"):
        in_template = True
    elif in_template and line.startswith("}}"):
        break
    elif in_template and line.startswith("|"):
        # 「|フィールド名 = 値」の行。最初の = で分ける
        parts = line[1:].split("=", 1)
        key = parts[0].strip()
        info[key] = parts[1].strip()
    elif in_template:
        # | で始まらない行は、直前のフィールドの値の続き
        info[key] = info[key] + "\n" + line

for key in info:
    # 強調マークアップを取り除く
    info[key] = re.sub(r"'{2,5}", "", info[key])
    # 内部リンクを取り除く（[[記事名|表示名]] は表示名、[[記事名]] は記事名だけ残す）
    info[key] = re.sub(r"\[\[(?:[^|\]]*\|)*([^|\]]*)\]\]", r"\1", info[key])

# 結果の表示
print("基礎情報（内部リンク除去後）:")
for key in info:
    print(key, ":", info[key])
