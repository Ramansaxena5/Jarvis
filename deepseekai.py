import requests
import json

# 🔑 Your DeepSeek API Key from OpenRouter
API_KEY = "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"

# 🌐 OpenRouter API endpoint
API_URL = "https://openrouter.ai/api/v1/chat/completions"

# Optional: You can replace with your own site or leave blank
# REFERER = "https://your-app.com"
# TITLE = "MyAIChat"

while True:
    user_input = input("\nAsk your question (or type 'exit' to quit): ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    # Prepare request
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
        # "HTTP-Referer": REFERER,
        # "X-Title": TITLE
    }

    payload = {
        "model": "deepseek/deepseek-r1-0528:free",
        "messages": [
            {
                "role": "user",
                "content": user_input
            }
        ]
     }

    try:
        response = requests.post(url=API_URL, headers=headers, data=json.dumps(payload))
        result = response.json()

        # Extract and print AI response
        reply = result["choices"][0]["message"]["content"]
        print("\nAI Answer:", reply)

    except Exception as e:
        print("\nError:", e)
