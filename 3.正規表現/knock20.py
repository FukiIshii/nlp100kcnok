# 20. JSONデータの読み込み

import gzip
import json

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

# 結果の表示
print(text)
