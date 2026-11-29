# 13. タブをスペースに置換

# 入力
filename = "popular-names.txt"
N = 10

# 処理
with open(filename, encoding="utf-8") as f:
    lines = f.readlines()

result = []
for line in lines[:N]:
    result.append(line.replace("\t", " "))

# 結果の表示
print("置換後:")
for line in result:
    print(line, end="")

# 確認コマンド: head -n 10 popular-names.txt | sed 's/\t/ /g'
