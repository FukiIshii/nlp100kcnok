# 46. 川柳の生成

from google import genai

# 入力
model = "gemini-3.5-flash-lite"
theme = "大学生の日常"
filename = "output/senryu.txt"

# 処理
prompt = f"「{theme}」をお題にした川柳を10個作ってください。"
prompt += "1行に1個ずつ、川柳だけを出力してください。番号や説明は付けないでください。"
client = genai.Client()
interaction = client.interactions.create(model=model, input=prompt)

# 処理（空行を除いて、1行を1つの川柳として集める）
senryus = []
for line in interaction.output_text.split("\n"):
    if line.strip() != "":
        senryus.append(line.strip())

# 処理（47と48で使うので、ファイルに保存する）
with open(filename, "w", encoding="utf-8") as f:
    for senryu in senryus:
        f.write(senryu + "\n")

# 結果の表示
print("お題:", theme)
print("川柳:")
for senryu in senryus:
    print(senryu)
