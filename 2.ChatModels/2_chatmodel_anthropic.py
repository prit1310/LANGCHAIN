from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model="gemini-2.0-flash",max_output_tokens=10)

result = model.invoke("Give me information about gandhinagar university")

print(result.content)