# 11. 先頭からN行を出力

# 入力
filename = "popular-names.txt"
N = 10

# 処理
with open(filename, encoding="utf-8") as f:
    lines = f.readlines()

head_lines = lines[:N]

# 結果の表示（行末の改行が残っているので、end="" で二重の改行を防ぐ）
print("先頭の行:")
for line in head_lines:
    print(line, end="")

# 確認コマンド: head -n 10 popular-names.txt
