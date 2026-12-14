# 35. 係り受け木

import spacy
from spacy import displacy

# 入力
text = "メロスは激怒した。"
svg_filename = "output/output35.svg"

# 処理
nlp = spacy.load("ja_ginza")
doc = nlp(text)

# 係り受け木のSVG画像をつくる（jupyter=False にすると、表示せずに文字列で受け取れる）
svg = displacy.render(doc, style="dep", jupyter=False)
with open(svg_filename, "w", encoding="utf-8") as f:
    f.write(svg)

# 結果の表示（Colabではそのまま木が表示される。スクリプトで動かしたときは画像ファイルを開く）
displacy.render(doc, style="dep")
print("係り受け木を保存しました:", svg_filename)
