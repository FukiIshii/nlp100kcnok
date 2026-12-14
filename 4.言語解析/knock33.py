# 33. 係り受け解析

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

# 処理（token.head が係り先。文の根（ROOT）は自分自身が係り先になるので除く）
pairs = []
for token in doc:
    if token.head != token:
        pairs.append(token.text + "\t" + token.head.text)

# 結果の表示
print("係り元\t係り先")
for pair in pairs:
    print(pair)
