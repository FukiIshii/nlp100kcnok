# 22. カテゴリ名の抽出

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
categories = []
for line in lines:
    # [[Category:名前]] や [[Category:名前|表示順]] の「名前」の部分を取り出す
    match = re.search(r"\[\[Category:([^|\]]+)", line)
    if match:
        categories.append(match.group(1))

# 結果の表示
print("カテゴリ名:")
for category in categories:
    print(category)
