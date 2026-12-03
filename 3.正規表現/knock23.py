# 23. セクション構造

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
sections = []
for line in lines:
    # 「==名前==」の形の行。\1 は最初の ( ) と同じ = の並びを表す
    match = re.match(r"(={2,})\s*(.+?)\s*\1$", line)
    if match:
        level = len(match.group(1)) - 1  # == がレベル1、=== がレベル2
        name = match.group(2)
        sections.append([level, name])

# 結果の表示
print("セクション名とレベル:")
for section in sections:
    print(section[0], section[1])
