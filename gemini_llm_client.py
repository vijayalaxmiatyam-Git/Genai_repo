import requests

url = "http://localhost:8000/geminiask"  # Updated to port 8000
# url = "http://localhost:8000/generate" # A common endpoint for testing POST requests
# json_data = {"prompt": "what is the temp of today in new york?"}

json_data = {"prompt": "who is captain america"}

try:
  response = requests.post(url, json=json_data)

  print(f"Status Code: {response.status_code}")
  print("Response JSON:")
  print(response.json())

except requests.exceptions.RequestException as e:
  print(f"An error occurred: {e}")