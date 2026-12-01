import requests
import gradio as gr

url = "http://localhost:8000/geminiask"  # Updated to port 8000
# url = "http://localhost:8000/generate" # A common endpoint for testing POST requests
# json_data = {"prompt": "what is the temp of today in new york?"}

json_data = {"prompt": "who is captain america"}

def chat_fn(message,hist):
  try:
    prmp = f"you are a helpful assistant. {message}. This is the conversation history {hist}"
    resp = requests.post(url, json={"prompt": prmp})
    if resp.status_code == 200:
      return resp.json()["generated_text"]
    return f"Error {resp.status_code}: {resp.text}"
  except Exception as e:
    return f"API Error: {str(e)}"


gr.ChatInterface(
    fn=chat_fn,
    title="VJ's Gemini Chatbot",
).launch(server_name="0.0.0.0", server_port=8989, share=True)