# 30. 動詞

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

# 処理（品詞の細分類 tag_ が「動詞」で始まるトークンを集める）
verbs = []
for token in doc:
    if token.tag_.startswith("動詞"):
        verbs.append(token.text)

# 結果の表示
print("動詞:", verbs)
