import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GOOGLE_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

def reviewer_agent(content):

    prompt = f"""
    Review and improve this:

    {content}
    """

    response = model.generate_content(prompt)

    return response.text