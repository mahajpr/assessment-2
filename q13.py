from groq import Groq
client = Groq(api_key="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")
question="what is mean by global warming"
cot_system_prompt=""" you are reasoning assistant
answer the with the step by step order
give the clear explanation"""
short_system_prompt=""" you are a concise assistant
do not give the explaination
give one line answer"""
cot_response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content":cot_system_prompt},
            {"role": "user", "content": question}
        ]
    )
cot_answer=cot_response.choices[0].message.content
short_response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content":short_system_prompt},
            {"role": "user", "content": question}
        ]
    )
short_answer=short_response.choices[0].message.content
print(question)
print(cot_answer)
print(short_answer)
