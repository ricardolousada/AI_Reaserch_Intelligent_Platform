
from services.llm_client import client, OPENROUTER_MODEL

response = client.chat.completions.create(
    model=OPENROUTER_MODEL,
    messages=[
        {
            "role": "user",
            "content": "Explain Agentic AI in three sentences."
        }
    ],
    max_tokens=300
)

print("\n===== OPENROUTER RESPONSE =====")
print(response.choices[0].message.content)
