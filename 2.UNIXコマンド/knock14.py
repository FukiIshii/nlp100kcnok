# 14. 1列目を出力

# 入力
filename = "popular-names.txt"
N = 10

# 処理
with open(filename, encoding="utf-8") as f:
    lines = f.readlines()

names = []
for line in lines[:N]:
    columns = line.split("\t")
    names.append(columns[0])

# 結果の表示
print("1列目:")
for name in names:
    print(name)

# 確認コマンド: head -n 10 popular-names.txt | cut -f 1
