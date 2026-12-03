# 24. ファイル参照の抽出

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

# [[File:名前|...]] や [[ファイル:名前|...]] の「名前」の部分をすべて取り出す
files = re.findall(r"\[\[(?:File|ファイル|Image|画像):([^|\]\n]+)", text)

# 結果の表示
print("メディアファイル:")
for file in files:
    print(file)
