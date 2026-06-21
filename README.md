# 🎨 AI Image Generation Chatbot

## What the project does
This is a Streamlit-based web application that generates custom AI images using the Stability AI (SDXL 1.0) API. Users can input text prompts, apply specific aesthetic styles, choose image dimensions, and utilize negative prompting to filter out unwanted elements. It also features a randomized idea generator and a session gallery.

## How to run it locally
1. Clone this repository to your local machine.
2. Create and activate a Python virtual environment.
3. Install the required dependencies by running: `pip install -r requirements.txt`
4. Start the application by running: `streamlit run app.py`

## How to add your API key
To run this locally, you must create a file named `.env` in the root directory. Inside that file, paste your API key like this:
`STABILITY_API_KEY="your_actual_api_key_here"`

## How to deploy it
This project is designed to be easily deployed using **Streamlit Community Cloud**.
1. Push the code to a public GitHub repository.
2. Log into Streamlit Cloud and click "New App", linking it to your GitHub repo.
3. Before clicking deploy, go to "Advanced Settings" and paste your API key into the "Secrets" section so the live app can access it securely.

## Known Limitation
AI diffusion models (like SDXL) sometimes struggle with complex mathematical negation. For example, explicitly writing "one headed" in the negative prompt to prevent a multi-headed dragon can sometimes confuse the text encoder into emphasizing the word "head," yielding the opposite result. Negative prompts work best with explicit exclusion concepts (e.g., "blurry, text, extra limbs").