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

def planner_agent(task):

    prompt = f"""
    Break this task into steps:

    Task:
    {task}
    """

    response = model.generate_content(prompt)

    return response.text