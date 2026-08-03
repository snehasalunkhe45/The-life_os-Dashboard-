import os
from dotenv import load_dotenv
import requests
from google import genai

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')

# Get models
url = f"https://generativelanguage.googleapis.com/v1beta/models?key={api_key}"
r = requests.get(url)
models = r.json().get('models', [])

client = genai.Client(api_key=api_key)

found = False
for m in models:
    name = m['name'].replace('models/', '')
    print(f"Testing {name}...")
    try:
        response = client.models.generate_content(
            model=name,
            contents="Say hi"
        )
        print(f"SUCCESS with {name}: {response.text}")
        found = True
        break
    except Exception as e:
        print(f"FAILED with {name}")

if not found:
    print("No working models found.")
