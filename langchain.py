# LangChain Integration
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="deepseek-v4-flash-202605",
    openai_api_key="sk-your-key-here",
    openai_api_base="https://api.gomixapi.com/v1"
)
