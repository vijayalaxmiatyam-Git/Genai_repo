import os
from fastapi import FastAPI
from google import genai
from google.genai import types
from pydantic import BaseModel

app = FastAPI()


class RequestData(BaseModel):
  prompt: str
  max_length: int = 20


@app.get("/")
def read_root():
  return {"message": "Gemini LLM Server is running. Use POST on /geminiask"}


@app.post("/geminiask")
def generate_ans(data: RequestData):
  # Automatically picks up GEMINI_API_KEY from your environment variables
  client = genai.Client()

  my_sys_inst = (
      "You are a helpful Chatbot. Please answer by understanding the user"
      " questions."
  )

  response = client.models.generate_content(
      model="gemini-2.0-flash",
      contents=data.prompt,
      config=types.GenerateContentConfig(
          system_instruction=my_sys_inst,
          max_output_tokens=data.max_length,
      ),
  )

  return {
      "generated_text": response.text
      + " This is generated text by Gemini LLM."
  }


if __name__ == "__main__":
  import uvicorn

  uvicorn.run(app, host="localhost", port=8000)