# 15. ファイルをN分割する

import os

# 入力
filename = "popular-names.txt"
N = 10
output_dir = "output/split"

# 処理
with open(filename, encoding="utf-8") as f:
    lines = f.readlines()

# 1ファイルあたりの行数（割り切れないときは切り上げる）
size = (len(lines) + N - 1) // N

os.makedirs(output_dir, exist_ok=True)
output_files = []
line_counts = []
for i in range(N):
    part = lines[i * size:(i + 1) * size]
    output_file = f"{output_dir}/split_{i:02}.txt"  # {i:02} は 00, 01, ... の2桁にする指定
    with open(output_file, "w", encoding="utf-8") as f:
        f.writelines(part)
    output_files.append(output_file)
    line_counts.append(len(part))

# 結果の表示
print("分割結果:")
for i in range(N):
    print(output_files[i], line_counts[i], "行")

# 確認コマンド: split -l 278 -d --additional-suffix=.txt popular-names.txt split_
