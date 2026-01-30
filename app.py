import google.generativeai as genai
import os

# 配置 API
genai.configure(api_key="AIzaSyBkeU9MNaWjssIPDZgpg4XXcWhzyG5Ce5A")
model = genai.GenerativeModel('gemini-1.5-flash')

print("--- 欢迎使用你的专属 AI 程序 ---")
print("提示：输入 'exit' 可以退出程序\n")

while True:
    user_q = input("你：")
    if user_q.lower() == 'exit':
        break
    try:
        response = model.generate_content(user_q)
        print(f"\nAI：{response.text}\n")
    except Exception as e:
        print(f"出错啦：{e}")
