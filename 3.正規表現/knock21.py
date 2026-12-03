# 21. カテゴリ名を含む行を抽出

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
category_lines = []
for line in lines:
    if "[[Category:" in line:
        category_lines.append(line)

# 結果の表示
print("カテゴリ名を含む行:")
for line in category_lines:
    print(line)
