import os
from dotenv import load_dotenv

load_dotenv()

import openai
import anthropic
import google.generativeai as gemini
import groq 
import xai_sdk
import ollama

openai_Cliente = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
# authropic_Cliente = anthropic.Anthropic(api_key=os.getenv("ANTHOPIC_API_KEY"))
# #xai_Cliente = xai_sdk.client(api_key=os.getenv("XAI_API_KEY"))
# gemini.configure(api_key=os.getenv("GOOGLE_API_KEY"))
# groq_Cliente = groq.Groq(api_key=os.getenv("GROO_API_KEY"))

response = openai_Cliente.responses.create(
    model='gpt-5-nano',
    reasoning={
        "effort":"low"

    },

    input= [
        {
            "role":"system",
            "content":[
                {
                    "type":"input_text",
                    "text":"seja direto e consiso, use uma unica frase nas respostas"
                }
            ]
        },
        {
            "role":"user",
            "content":[
                {
                    "type":"input_text",
                    "text":"Qua o sentido da vida?"
                }
                
            ]
        }
    ]
)

print(response.output_text)
