# 44. 対話

from google import genai

# 入力
model = "gemini-3.5-flash-lite"
question = """
つばめちゃんは渋谷駅から東急東横線に乗り、自由が丘駅で乗り換えました。東急大井町線の大井町方面の電車に乗り換えたとき、各駅停車に乗車すべきところ、間違えて急行に乗車してしまったことに気付きました。自由が丘の次の急行停車駅で降車し、反対方向の電車で一駅戻った駅がつばめちゃんの目的地でした。目的地の駅の名前を答えてください。
"""

# 処理（路線を順に考える必要があるので、thinking_level を high にして、答える前によく考えさせる）
client = genai.Client()
interaction = client.interactions.create(
    model=model,
    input=question,
    generation_config={"thinking_level": "high"},
)

# 結果の表示
print("応答:")
print(interaction.output_text)
