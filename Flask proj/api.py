from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

class NLPAPI:
    def __init__(self):
        self.client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
        self.model = "gemini-3.5-flash-lite"

    def ner(self, text):
        prompt = (
            "Perform Named Entity Recognition (NER) on the following text. "
            "List each entity and its type (e.g., Person, Organization, Location, Date) clearly:\n\n"
            f"{text}"
        )
        response = self.client.models.generate_content(model=self.model, contents=prompt)
        return response.text

    def sentiment(self, text):
        prompt = (
            "Perform Sentiment Analysis on the following text. "
            "State whether it is Positive, Negative, or Neutral, and give a 1-sentence reason:\n\n"
            f"{text}"
        )
        response = self.client.models.generate_content(model=self.model, contents=prompt)
        return response.text

    def abuse(self, text):
        prompt = (
            "Check the following text for abusive, toxic, or offensive language. "
            "State whether it is Abusive or Safe, and briefly explain why:\n\n"
            f"{text}"
        )
        response = self.client.models.generate_content(model=self.model, contents=prompt)
        return response.text