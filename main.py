from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel
import openai
from pathlib import Path

app = FastAPI()

# Initialize OpenAI client
client = openai.OpenAI(
    api_key="sk-UQpuVHzLtvE-PVsKgqR0oQ",
    base_url="https://agent.dev.hyperverge.org"
)

# Pydantic model for input
class ScriptInput(BaseModel):
    script: str

@app.get("/")
def landing():
    return {"message": "Welcome to the Mock Interview Feedback API!"}

@app.post("/evaluate")
async def evaluate_script(input_data: ScriptInput):
    try:
        transcript = input_data.script

        prompt = f"""
        You are a mock interview evaluator. Analyze the following answer given by a candidate on the following question:

        question: What is the difference between array and linked list ?

        Answer: "{transcript}"

        Score the candidate on the following criteria out of 10:
        - Content
        - Structure
        - Clarity
        - Delivery

        Also give a brief summary and 3 actionable tips for improvement.
        """

        # Send to OpenAI
        response = client.chat.completions.create(
            model="openai/gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        result = response.choices[0].message.content

        # Write result to analysis.txt
        Path("analysis.txt").write_text(result, encoding="utf-8")

        # Return result in API response
        return {"evaluation": result}

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
