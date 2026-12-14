# 34. 主述の関係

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

# 処理（dep_ が nsubj（主語）の「メロス」について、その係り先を述語として集める）
predicates = []
for token in doc:
    if token.text == "メロス" and token.dep_ == "nsubj":
        predicates.append(token.head.text)

# 結果の表示
print("「メロス」が主語のときの述語:", predicates)
