# 47. LLMによる評価

import re
import time

from google import genai

# 入力
model = "gemini-3.5-flash-lite"
theme = "大学生の日常"
filename = "output/senryu.txt"  # 46で作った川柳
wait_seconds = 5  # 1分あたりの回数制限を超えないように、1回ごとに待つ秒数

# 処理（川柳を読み込む）
senryus = []
with open(filename, encoding="utf-8") as f:
    for line in f:
        senryus.append(line.strip())

# 処理（川柳を1つずつ評価させる）
client = genai.Client()
scores = []
for senryu in senryus:
    prompt = f"あなたは川柳の審査員です。「{theme}」をお題にした次の川柳の面白さを、"
    prompt += "1（つまらない）から10（とても面白い）の10段階で評価し、数字だけを出力してください。\n\n"
    prompt += f"川柳: {senryu}"
    interaction = client.interactions.create(model=model, input=prompt)
    score = int(re.search(r"\d+", interaction.output_text).group())  # 応答から数字を取り出す
    scores.append((senryu, score))
    time.sleep(wait_seconds)

# 結果の表示
print("面白さ（10段階）:")
for senryu, score in scores:
    print(score, senryu, sep="\t")
