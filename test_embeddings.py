import ollama

response = ollama.embeddings(
    model="nomic-embed-text",
    prompt="Embedding generated"
)

embedding = response["embedding"]

print("Embedding generated successfully")
print("Vector length:", len(embedding))
print("First 10 values:", embedding[:10])