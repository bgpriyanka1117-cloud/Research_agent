import os
from groq import Groq
from api_key import GROQ_API_KEY   # file me key stored hai

# ✅ Client create
client = Groq(api_key=GROQ_API_KEY)

def call_llm(prompt):
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "user", "content": prompt}
            ],
           
             temperature=0.7,
        )

        return response.choices[0].message.content

    except Exception as e:
        return f"Error: {str(e)}"


# ✅ Test call
if __name__ == "__main__":
    output = call_llm("What is AI?")
    print(output)