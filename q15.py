from groq import Groq
client = Groq(api_key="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")
user_prompt="""AI should act as a reverse-sentiment analysis"""
input=("enter the statement")
response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content":"user_prompt"},
            {"role": "user", "content":"input"}
        ]
    )
print(input)
user_prompt=response.choices[0].message.content