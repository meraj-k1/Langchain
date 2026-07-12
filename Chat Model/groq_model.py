from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model = "meta-llama/llama-4-scout-17b-16e-instruct"
)

result = model.invoke("Do you know about USA vs Iran War")
print(result.content)