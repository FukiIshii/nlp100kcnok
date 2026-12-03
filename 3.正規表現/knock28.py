# 28. MediaWikiマークアップの除去

import gzip
import html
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
    value = info[key]
    # 強調マークアップを取り除く
    value = re.sub(r"'{2,5}", "", value)
    # 脚注 <ref>...</ref> と <ref ... /> を取り除く（. が改行にも一致するよう re.DOTALL を付ける）
    value = re.sub(r"<ref[^>]*?/>", "", value)
    value = re.sub(r"<ref.*?</ref>", "", value, flags=re.DOTALL)
    # 改行タグ <br /> を空白にする（取り除くと前後の文字がくっつくため）
    value = re.sub(r"<br\s*/?>", " ", value)
    # {{lang|言語コード|文字列}} は文字列だけ残す（リンクの中に入っていることがあるので、リンクより先に処理する）
    value = re.sub(r"\{\{lang\|[^|}]*\|([^}]*)\}\}", r"\1", value)
    # {{仮リンク|表示名|言語コード|外国語の記事名}} と {{center|文字列}} は最初の文字列だけ残す
    value = re.sub(r"\{\{(?:仮リンク|center)\|([^|}]*)[^}]*\}\}", r"\1", value)
    # 残ったテンプレート（{{0}} や {{en icon}} など）を取り除く
    value = re.sub(r"\{\{[^}]*\}\}", "", value)
    # 説明のないファイル参照 [[ファイル:名前]] を取り除く（説明がある場合は次の内部リンクの処理で説明だけ残る）
    value = re.sub(r"\[\[(?:File|ファイル):[^|\]]*\]\]", "", value)
    # 内部リンクを取り除く
    value = re.sub(r"\[\[(?:[^|\]]*\|)*([^|\]]*)\]\]", r"\1", value)
    # 外部リンク [http://... 表示名] は表示名だけ残す
    value = re.sub(r"\[https?://[^\s\]]+\s*([^\]]*)\]", r"\1", value)
    # &pound; のようなHTMLの特殊文字を普通の文字に戻す
    value = html.unescape(value)
    info[key] = value.strip()  # 前後の余分な空白を取り除く

# 結果の表示
print("基礎情報（マークアップ除去後）:")
for key in info:
    print(key, ":", info[key])
