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

def autonomous_loop(task):

    response = model.generate_content(task)

    answer = response.text

    for i in range(3):

        critique_prompt = f"""
        Critique this response and identify issues:

        {answer}
        """

        critique = model.generate_content(
            critique_prompt
        ).text

        improve_prompt = f"""
        Improve this response using feedback.

        Original Response:
        {answer}

        Feedback:
        {critique}
        """

        answer = model.generate_content(
            improve_prompt
        ).text

    return answer