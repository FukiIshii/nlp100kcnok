# 39. Zipfの法則

import gzip
import html
import json
import re
from collections import Counter

import matplotlib.pyplot as plt
import spacy

# 入力
filename = "jawiki-country.json.gz"
image_filename = "output/output39.png"

# 処理（gzipを開いて1行ずつJSONとして読み、各記事の本文からマークアップを取り除く）
nlp = spacy.load("ja_ginza")
articles = []
with gzip.open(filename, "rt", encoding="utf-8") as f:
    for line in f:
        article = json.loads(line)
        text = article["text"]
        # 脚注・HTMLコメント・その他のHTMLタグを取り除く（. が改行にも一致するよう re.DOTALL を付ける）
        text = re.sub(r"<ref[^>]*?/>", "", text)
        text = re.sub(r"<ref.*?</ref>", "", text, flags=re.DOTALL)
        text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
        text = re.sub(r"<[^>]+>", "", text)
        # 表 {| ... |} を取り除く
        text = re.sub(r"\{\|.*?\|\}", "", text, flags=re.DOTALL)
        # テンプレート {{...}} を取り除く（入れ子になっているので、中身に {} がないものから外側へ順に取り除く）
        while re.search(r"\{\{[^{}]*\}\}", text):
            text = re.sub(r"\{\{[^{}]*\}\}", "", text)
        # ファイルとカテゴリの行を取り除く
        text = re.sub(r"^\[\[(?:File|ファイル|Category):.*$", "", text, flags=re.MULTILINE)
        # 内部リンクは表示される文字だけ残す
        text = re.sub(r"\[\[(?:[^|\]]*\|)*([^|\]]*)\]\]", r"\1", text)
        # 外部リンク [http://... 表示名] は表示名だけ残し、残ったURLは取り除く
        text = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", text)
        text = re.sub(r"https?://\S+", "", text)
        # 強調マークアップ、見出しの = 、箇条書きの記号を取り除く
        text = re.sub(r"'{2,5}", "", text)
        text = re.sub(r"^=+\s*(.*?)\s*=+\s*$", r"\1", text, flags=re.MULTILINE)
        text = re.sub(r"^[*#:;]+", "", text, flags=re.MULTILINE)
        # &nbsp; のようなHTMLの特殊文字を普通の文字に戻す
        text = html.unescape(text)
        articles.append({"title": article["title"], "text": text})

# 処理（形態素解析。nlp.tokenizer は形態素に分けるだけなので速い。長い文は解析できないので、1行ずつ渡す）
for article in articles:
    tokens = []
    for line in article["text"].split("\n"):
        if line.strip() == "":
            continue
        for token in nlp.tokenizer(line):
            tokens.append(token)
    article["tokens"] = tokens

# 処理（記号や空白を除いて、単語の原型ごとに出現回数を数え、多い順に並べる）
counter = Counter()
for article in articles:
    for token in article["tokens"]:
        if token.tag_.startswith("補助記号") or token.is_space:
            continue
        counter[token.lemma_] += 1

ranks = []
counts = []
rank = 1
for word, count in counter.most_common():
    ranks.append(rank)
    counts.append(count)
    rank += 1

# 結果の表示（両対数グラフ。縦軸と横軸を対数目盛にする）
plt.figure(figsize=(6, 4))
plt.plot(ranks, counts)
plt.xscale("log")
plt.yscale("log")
plt.xlabel("rank")
plt.ylabel("frequency")
plt.title("Zipf's law")
plt.grid(True)
plt.savefig(image_filename)
plt.show()
print("グラフを保存しました:", image_filename)
