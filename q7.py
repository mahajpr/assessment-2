from groq import Groq
client = Groq(api_key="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")
input=("select the language:")
user_input=(""" ask the user to select the language
from tamil,hindi,malayalam""")
content="what is mean by global warming"
response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content":"user_input"},
            {"role": "user", "content":"input"}
        ]
    )
print(input)
print(content)
user_input=response.choices[0].message.content


