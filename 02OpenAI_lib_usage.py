from openai import OpenAI

# 1. Get OpenAI clinet
client = OpenAI(
    base_url= "https://dashscope.aliyuncs.com/compatible-mode/v1"
)
# 2. Call the model
response = client.chat.completions.create(
    model="qwen-plus-2025-07-28",
    messages=[
        {"role":"system", "content":"You are a Python expert, only give the concise answer"},
        {"role":"assistant", "content":"I am a Python expert, I will answer your questions concisely, what would you like to ask?"},
        {"role":"user", "content":"Output 1-10 numbers with python code."}
    ]

)
# 3. Process the response
print(response.choices[0].message.content)