from groq import Groq
client = Groq(api_key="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")
prompts=("You are a friendly Python tutor",
    "You are a strict  instructor",
    "You are a fun teacher",
    "You are a detailed mentor")
question="explain what python list"
for i in range(1,6):
    response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {"role": "system", "content": "prompts"},   
        {"role": "user", "content": question},    
    ],
)
answer=response.choices[0].message.content
print(prompts)
print(answer)