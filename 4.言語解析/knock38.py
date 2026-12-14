# 38. TF・IDF

import gzip
import html
import json
import math
import re
from collections import Counter

import spacy

# 入力
filename = "jawiki-country.json.gz"
target_title = "日本"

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

# 処理（TF: 日本の記事の中での出現割合、IDF: 全記事のうち、その名詞を含む記事の数から求める）
# 各記事に出てくる名詞の集合をつくる（IDFで「何記事に出てくるか」を数えるため）
doc_count = {}
for article in articles:
    nouns = set()
    for token in article["tokens"]:
        if token.tag_.startswith("名詞") and not token.tag_.startswith("名詞-数詞"):
            nouns.add(token.lemma_)
    for noun in nouns:
        if noun in doc_count:
            doc_count[noun] += 1
        else:
            doc_count[noun] = 1

# 日本の記事の名詞の出現回数
tf_count = Counter()
total = 0
for article in articles:
    if article["title"] == target_title:
        for token in article["tokens"]:
            if token.tag_.startswith("名詞") and not token.tag_.startswith("名詞-数詞"):
                tf_count[token.lemma_] += 1
                total += 1

# TF・IDFを計算する
scores = []
for noun in tf_count:
    tf = tf_count[noun] / total
    idf = math.log(len(articles) / doc_count[noun])
    scores.append((noun, tf, idf, tf * idf))
scores.sort(key=lambda x: x[3], reverse=True)

# 結果の表示
print("TF・IDFスコア上位20語:")
print("単語", "TF", "IDF", "TF・IDF", sep="\t")
for noun, tf, idf, tfidf in scores[:20]:
    print(noun, round(tf, 5), round(idf, 3), round(tfidf, 5), sep="\t")
