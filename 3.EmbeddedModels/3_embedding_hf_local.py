from langchain_huggingface import HuggingFaceEmbeddings

embedding = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

documents =[
    "Delhi is the capital of India",
    "Mumbai is the financial capital of India",
    "Chennai is the capital of Tamil Nadu",
    "Kolkata is the capital of West Bengal",
    "Hyderabad is the capital of Telangana",
    "Bengaluru is the capital of Karnataka",
]

result = embedding.embed_documents(documents)

print(str(result))