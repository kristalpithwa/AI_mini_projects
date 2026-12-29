import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

text = "I am learning Generative AI."

tokens = encoding.encode(text)

print("Token IDs:", tokens)
print("Token count:", len(tokens))
print("Decoded:", encoding.decode(tokens))