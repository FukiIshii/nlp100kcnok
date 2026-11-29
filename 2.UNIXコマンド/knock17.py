# 17. １列目の文字列の異なり

# 入力
filename = "popular-names.txt"

# 処理
names = set()
with open(filename, encoding="utf-8") as f:
    for line in f:
        columns = line.split("\t")
        names.add(columns[0])

# 結果の表示
print("種類数:", len(names))
print("名前の一覧:")
for name in sorted(names):
    print(name)

# 確認コマンド: cut -f 1 popular-names.txt | LC_ALL=C sort | uniq
