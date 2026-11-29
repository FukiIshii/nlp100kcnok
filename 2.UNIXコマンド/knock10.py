# 10. 行数のカウント

# 入力
filename = "popular-names.txt"

# 処理
count = 0
with open(filename, encoding="utf-8") as f:
    for line in f:
        count += 1

# 結果の表示
print("行数:", count)

# 確認コマンド: wc -l popular-names.txt
