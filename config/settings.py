import os
from dotenv import load_dotenv
load_dotenv()

class settings:
    API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
    ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
    DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")
    DI_ENDPOINT = os.getenv("AZURE_DI_ENDPOINT")
    DI_KEY = os.getenv("AZURE_DI_KEY")
