# 16. ランダムに各行を並び替える

import random

# 入力
filename = "popular-names.txt"

# 処理
with open(filename, encoding="utf-8") as f:
    lines = f.readlines()

random.seed(42)  # 毎回同じ結果になるようにseedを固定する
random.shuffle(lines)

# 結果の表示
print("並べ替え後:")
for line in lines:
    print(line, end="")

# 確認コマンド: shuf popular-names.txt
