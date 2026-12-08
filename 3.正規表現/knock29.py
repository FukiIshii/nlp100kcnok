# 29. 国旗画像のURLを取得する

import gzip
import json
import urllib.parse
import urllib.request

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

# 国旗画像のファイル名
flag_name = info["国旗画像"]

# MediaWiki API の imageinfo で、ファイル名をURLに変換する
params = urllib.parse.urlencode({
    "action": "query",
    "titles": "File:" + flag_name,
    "prop": "imageinfo",
    "iiprop": "url",
    "format": "json",
})
api_url = "https://ja.wikipedia.org/w/api.php?" + params
request = urllib.request.Request(api_url, headers={"User-Agent": "nlp100-knock"})  # User-Agent がないと断られることがある
with urllib.request.urlopen(request) as response:
    result = json.loads(response.read().decode("utf-8"))

# 結果から画像のURLを取り出す（pages の下のページ番号はファイルによって違い、前もってわからないので、for で取り出す）
for page in result["query"]["pages"].values():
    flag_url = page["imageinfo"][0]["url"]

# 結果の表示
print("国旗画像のファイル名:", flag_name)
print("国旗画像のURL:", flag_url)
