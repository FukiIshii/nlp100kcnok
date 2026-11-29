# 18. 各行の1列目の文字列の出現頻度を求め、出現頻度の高い順に並べる

# 入力
filename = "popular-names.txt"

# 関数の定義（並べ替えの基準として出現頻度を返す）
def get_count(item):
    return item[1]

# 処理
counts = {}
with open(filename, encoding="utf-8") as f:
    for line in f:
        name = line.split("\t")[0]
        if name in counts:
            counts[name] += 1
        else:
            counts[name] = 1

# 先に名前順に並べてから頻度順に並べる（頻度が同じ名前は名前順のまま残る）
name_order = sorted(counts.items())
result = sorted(name_order, key=get_count, reverse=True)

# 結果の表示
print("出現頻度と名前:")
for name, count in result:
    print(count, name)

# 確認コマンド: cut -f 1 popular-names.txt | LC_ALL=C sort | uniq -c | LC_ALL=C sort -k1,1nr -k2,2
