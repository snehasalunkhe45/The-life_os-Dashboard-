import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv('GEMINI_API_KEY')
client = genai.Client(api_key=api_key)

models_to_test = ['gemini-2.0-flash-lite-0', 'gemini-2.5-pro', 'gemini-2.5-flash', 'gemini-2.0-flash']

for m in models_to_test:
    print(f"Testing {m}...")
    try:
        response = client.models.generate_content(
            model=m,
            contents="Say hi"
        )
        print(f"SUCCESS with {m}: {response.text}")
        break # stop immediately on the first successful model
    except Exception as e:
        print(f"FAILED with {m}: {e}")
