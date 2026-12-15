# 45. マルチターン対話

from google import genai

# 入力
model = "gemini-3.5-flash-lite"
question1 = """
つばめちゃんは渋谷駅から東急東横線に乗り、自由が丘駅で乗り換えました。東急大井町線の大井町方面の電車に乗り換えたとき、各駅停車に乗車すべきところ、間違えて急行に乗車してしまったことに気付きました。自由が丘の次の急行停車駅で降車し、反対方向の電車で一駅戻った駅がつばめちゃんの目的地でした。目的地の駅の名前を答えてください。
"""
question2 = """
さらに、つばめちゃんが自由が丘駅で乗り換えたとき、先ほどとは反対方向の急行電車に間違って乗車してしまった場合を考えます。目的地の駅に向かうため、自由が丘の次の急行停車駅で降車した後、反対方向の各駅停車に乗車した場合、何駅先の駅で降りれば良いでしょうか？
"""

# 処理（1つ目の問いかけ。thinking_level を high にして、答える前によく考えさせる）
client = genai.Client()
interaction1 = client.interactions.create(
    model=model,
    input=question1,
    generation_config={"thinking_level": "high"},
)

# 処理（2つ目の問いかけ。前の応答のidを渡すと、それまでのやりとりを踏まえて答えてくれる）
interaction2 = client.interactions.create(
    model=model,
    input=question2,
    generation_config={"thinking_level": "high"},
    previous_interaction_id=interaction1.id,
)

# 結果の表示
print("1つ目の応答:")
print(interaction1.output_text)
print()
print("2つ目の応答:")
print(interaction2.output_text)
