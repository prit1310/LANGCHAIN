from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = GoogleGenerativeAIEmbeddings(model='models/embedding-001',dimensions=32)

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