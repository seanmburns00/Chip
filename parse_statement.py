
#? This script sends a response request to open ai and returns the response

#imports
import os
#import openai #pip install openai==0.28
import requests
import json

from dotenv import load_dotenv

# load env file for tokens
load_dotenv("Tokens.env")

#changed temp from .8 to 1 (repetitiveness)
def parse(background, user, length, tone, input, temp=1.0, max_tokens=200, voice="informal"):

    # Load your API key from env file
    #openai.api_key = os.environ['OPENAI']


    # Send request to openai and get response json
    #responseJSON = openai.Completion.create(
    #    model="gpt-3.5-turbo-instruct",
    #    prompt=background + "Create a " + length + ", " + tone + " and " + voice + " response to " + user + ": Chip, " + input + "\n \n Chip: ",
    #    temperature=temp,
    #    max_tokens=max_tokens,
    #    top_p=1,
    #    frequency_penalty=0.2,
    #    presence_penalty=0.2
    #)

    response = requests.post(
        url="https://openrouter.ai/api/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {os.environ['DEEPSEEK']}",
            "Content-Type": "application/json"
        },
        data=json.dumps({
            "model": "deepseek/deepseek-r1:free", # Optional
            "messages": [
            {
                "role": "user", 
                "content": f"{background} Create a {length}, {tone}, and response to {user}: Chip, {input}\n \n"
            }],
            "top_p": 1,
            "temperature": temp,
            "frequency_penalty": 0.2,
            "presence_penalty": 0.2,
            "repetition_penalty": 1,
            "top_k": 0,
        })
    )

    # Parse JSON response
    try:
        response_data = response.json()
        responseText = response_data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, json.JSONDecodeError) as e:
        print("Error extracting content:", e)

    # get text form json and return
    #responseText = responseJSON.get("choices")[0].get("text")
    return responseText