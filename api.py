import requests
import os
from dotenv import load_dotenv

load_dotenv()
STABILITY_API_KEY = os.getenv("STABILITY_API_KEY")
API_URL = "https://api.stability.ai/v1/generation/stable-diffusion-xl-1024-v1-0/text-to-image"

# 1. Added negative_prompt to the function arguments
def generate_image(prompt, style, width=1024, height=1024, negative_prompt=""):
    if style != "None":
        final_prompt = f"{prompt}, {style} aesthetic, highly detailed"
    else:
        final_prompt = prompt

    headers = {
        "Accept": "image/png",
        "Authorization": f"Bearer {STABILITY_API_KEY}",
        "Content-Type": "application/json"
    }

    # 2. Package the prompts with weights
    text_prompts = [{"text": final_prompt, "weight": 1}]
    
    # 3. If the user typed a negative prompt, add it with a negative weight!
    if negative_prompt:
        text_prompts.append({"text": negative_prompt, "weight": -1})

    payload = {
        "text_prompts": text_prompts,
        "cfg_scale": 7,
        "height": height,
        "width": width,
        "samples": 1,
        "steps": 30,
    }

    response = requests.post(API_URL, headers=headers, json=payload)

    if response.status_code == 200:
        return response.content 
    else:
        raise Exception(f"API Error: {response.status_code} - {response.text}")