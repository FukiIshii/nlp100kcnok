# 40. Zero-Shot推論

from google import genai

# 入力
model = "gemini-3.5-flash-lite"
question = """
9世紀に活躍した人物に関係するできごとについて述べた次のア～ウを年代の古い順に正しく並べよ。

ア　藤原時平は，策謀を用いて菅原道真を政界から追放した。
イ　嵯峨天皇は，藤原冬嗣らを蔵人頭に任命した。
ウ　藤原良房は，承和の変後，藤原氏の中での北家の優位を確立した。
"""

# 処理（例を見せずに、問題だけを渡す。APIキーは環境変数 GEMINI_API_KEY から自動で読まれる）
client = genai.Client()
interaction = client.interactions.create(model=model, input=question)

# 結果の表示
print("解答:")
print(interaction.output_text)
