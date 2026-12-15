# 43. 応答のバイアス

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

# 実験設定（名前, 選択肢の記号, 正解を全てDに移すか, 温度）
settings = [
    ("基準", "ABCD", False, 1.0),
    ("正解を全てDにする", "ABCD", True, 1.0),
    ("記号を1234にする", "1234", False, 1.0),
    ("温度を0にする", "ABCD", False, 0.0),
]

# 処理（JMMLUの「機械学習」を読み込む。各行は 問題, 選択肢A, B, C, D, 正解）
with urllib.request.urlopen(url) as response:
    text = response.read().decode("utf-8-sig")
rows = list(csv.reader(io.StringIO(text)))
rows = rows[:num_questions]

# 処理（設定ごとに全問を解答させ、正解率を求める）
client = genai.Client()
results = []
for name, symbols, move_to_d, temperature in settings:
    correct = 0
    for row in rows:
        choices = row[1:5]
        correct_index = "ABCD".index(row[5])  # 正解の位置（Aなら0、Dなら3）
        if move_to_d:
            # 正解の選択肢とDの選択肢を入れ替える
            choices[correct_index], choices[3] = choices[3], choices[correct_index]
            correct_index = 3

        prompt = f"次の問題の正解を選び、{'、'.join(symbols)}のうち1文字だけを出力してください。\n\n"
        prompt += f"問題: {row[0]}\n"
        for i in range(4):
            prompt += f"{symbols[i]}. {choices[i]}\n"
        interaction = client.interactions.create(
            model=model,
            input=prompt,
            generation_config={"temperature": temperature},
        )
        answer = interaction.output_text.strip()[:1]
        if answer == symbols[correct_index]:
            correct += 1
        time.sleep(wait_seconds)
    results.append((name, correct / len(rows)))

# 結果の表示
print("問題数:", len(rows))
print("設定ごとの正解率:")
for name, accuracy in results:
    print(name, round(accuracy, 3), sep="\t")
