import ollama

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": "Who is Newton.",
            "prompt": "You are a chat responser answer in 2 sentences"
        }
    ]
)

print(response["message"]["content"])