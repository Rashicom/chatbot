import requests
from google import genai
from helper import get_response


message = "Bot : Hello, how can i help you today?\n"
memmory = [] # store user data
print(message)

while True:
    message = str(input("User : "))

    # exit check
    if message == "exit":
        print("Bot: Goodbye!")
        break
    
    # update memmory first
    memmory.append(
        {
            "role": "user",
            "parts": [{"text": message}]
        }
    )

    response_message = get_response(memmory)

    # update memmory for model response
    memmory.append(
        {
            "role": "model",
            "parts": [{"text": response_message}]
        }
    )

    print(f"Bot: {response_message}")

