from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic


load_dotenv()  # Load environment variables from .env file  

llm = ChatOpenAI(model="gpt-3.5-turbo", temperature=0)
# llm = ChatAnthropic(model="Claude Haiku 3", temperature=0)
response = llm.invoke("1+1")
print(response)