from config import MODEL, get_client

client = get_client()

interaction = client.interactions.create(
    model=MODEL,
    input="Explain what an API is in two sentences.",
)

print(interaction.output_text)

print("\n--- usage ---")
print(interaction.usage)
