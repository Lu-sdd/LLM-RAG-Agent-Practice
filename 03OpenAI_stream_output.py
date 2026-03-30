from openai import OpenAI

# 1. Get OpenAI clinet
client = OpenAI(
    base_url= "https://dashscope.aliyuncs.com/compatible-mode/v1"
)
# 2. Call the model
response = client.chat.completions.create(
    model="qwen-plus-2025-07-28",
    messages=[
        {"role":"system", "content":"You are a Python expert, give more details in the answer"},
        {"role":"assistant", "content":"I am a Python expert, I will answer your questions, what would you like to ask?"},
        {"role":"user", "content":"Output 1-10 numbers with python code."}
    ],
    stream=True # Turn on stream output
)
# 3. Process the response 
print(response)

for chunk in response:
    print(
        chunk.choices[0].delta.content,
        end=" ",                 # 每一段之间以空格分隔
        flush=True               # 立刻刷新缓冲区
    )