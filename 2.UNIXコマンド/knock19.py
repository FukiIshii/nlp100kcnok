# 19. 3列目の数値の降順に各行を並び替える

# 入力
filename = "popular-names.txt"

# 関数の定義（並べ替えの基準として3列目の人数を返す）
def get_number(line):
    columns = line.split("\t")
    return int(columns[2])  # 文字列のままだと数値の大小で並ばないので int にする

# 処理
with open(filename, encoding="utf-8") as f:
    lines = f.readlines()

result = sorted(lines, key=get_number, reverse=True)

# 結果の表示
print("並べ替え後:")
for line in result:
    print(line, end="")

# 確認コマンド: sort -s -t $'\t' -k 3,3nr popular-names.txt
