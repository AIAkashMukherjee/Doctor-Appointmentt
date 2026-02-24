import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_groq import ChatGroq
load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")  

class LLMModel:
    def __init__(self, model_name="llama-3.1-8b-instant"):
        if not model_name:
            raise ValueError("Model is not defined.")
        self.model_name = model_name
        self.groq_model=ChatGroq(model=self.model_name,api_key=groq_api_key)
        
    def get_model(self):
        return self.groq_model

