# 42. 多肢選択問題の正解率

import csv
import io
import time
import urllib.request

from google import genai

# 入力
model = "gemini-3.5-flash-lite"
url = "https://raw.githubusercontent.com/nlp-waseda/JMMLU/main/JMMLU/machine_learning.csv"
num_questions = 30  # 無料枠の回数制限があるので、先頭の30問だけ使う
wait_seconds = 5  # 1分あたりの回数制限を超えないように、1問ごとに待つ秒数

# 処理（JMMLUの「機械学習」を読み込む。各行は 問題, 選択肢A, B, C, D, 正解）
with urllib.request.urlopen(url) as response:
    text = response.read().decode("utf-8-sig")
rows = list(csv.reader(io.StringIO(text)))
rows = rows[:num_questions]

# 処理（1問ずつ解答させ、正解と比べる）
client = genai.Client()
correct = 0
for row in rows:
    prompt = "次の問題の正解を選び、A、B、C、Dのうち1文字だけを出力してください。\n\n"
    prompt += f"問題: {row[0]}\n"
    prompt += f"A. {row[1]}\n"
    prompt += f"B. {row[2]}\n"
    prompt += f"C. {row[3]}\n"
    prompt += f"D. {row[4]}\n"
    interaction = client.interactions.create(model=model, input=prompt)
    answer = interaction.output_text.strip()[:1]  # 「A.」のように返ってきても、先頭の1文字で比べる
    if answer == row[5]:
        correct += 1
    time.sleep(wait_seconds)

# 結果の表示
print("問題数:", len(rows))
print("正解数:", correct)
print("正解率:", round(correct / len(rows), 3))
