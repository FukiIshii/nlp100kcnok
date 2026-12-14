# 32. 「AのB」

import spacy

# 入力
text = """
メロスは激怒した。
必ず、かの邪智暴虐の王を除かなければならぬと決意した。
メロスには政治がわからぬ。
メロスは、村の牧人である。
笛を吹き、羊と遊んで暮して来た。
けれども邪悪に対しては、人一倍に敏感であった。
"""

# 処理（GiNZAのモデルで言語解析する）
nlp = spacy.load("ja_ginza")
doc = nlp(text.replace("\n", ""))  # 改行が1つのトークンになるのを防ぐため、取り除いてから解析する

# 処理（「名詞 + の + 名詞」と並んだトークンを探す。先頭と末尾は範囲の外なので除く）
phrases = []
for i in range(1, len(doc) - 1):
    before = doc[i - 1]
    after = doc[i + 1]
    if doc[i].text == "の" and before.tag_.startswith("名詞") and after.tag_.startswith("名詞"):
        phrases.append(before.text + "の" + after.text)

# 結果の表示
print("「AのB」:", phrases)
