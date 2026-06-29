import os
from dotenv import load_dotenv
from openai import AzureOpenAI

load_dotenv()

# 1. Initialize Client for GPT-5.4 mini
client_mini = AzureOpenAI(
    api_key=os.getenv("AZURE_MINI_API_KEY"),
    api_version="2026-03-05",
    azure_endpoint=os.getenv("AZURE_MINI_ENDPOINT")
)


DEPLOYMENT_MINI = os.getenv("AZURE_MINI_DEPLOYMENT", "gpt-5.4-mini")

# 2. Initialize Client for GPT-5.4 Main
client_main = AzureOpenAI(
    api_key=os.getenv("AZURE_MAIN_API_KEY"),
    api_version="2026-03-05",
    azure_endpoint=os.getenv("AZURE_MAIN_ENDPOINT")
)


DEPLOYMENT_MAIN = os.getenv("AZURE_MAIN_DEPLOYMENT", "gpt-5.4")