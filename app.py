import streamlit as st
import random
from api import generate_image

# Page Config
st.set_page_config(page_title="AI Image Generator", page_icon="🎨", layout="centered")

# --- APP MEMORY SETUP ---
# Create memory for the text box and the gallery history
if "current_prompt" not in st.session_state:
    st.session_state.current_prompt = ""
if "history" not in st.session_state:
    st.session_state.history = []

st.title("🎨 AI Image Generation Chatbot")
st.write("Type a prompt, pick an aesthetic, and let the AI do the rest!")

# --- RANDOM IDEA GENERATOR ---
ideas = [
    "A futuristic Indian city at night with neon lights",
    "A Royal Challengers Bengaluru cricket match painted by Van Gogh",
    "A cyberpunk market selling glowing robotic fruit",
    "An astronaut drinking chai on Mars",
    "A fierce dragon made entirely of blue fire"
]

# When clicked, pick a random idea and save it to memory
if st.button("🎲 Need inspiration? Surprise Me!"):
    st.session_state.current_prompt = random.choice(ideas)

# --- USER INPUTS ---
# The text box now reads from the 'current_prompt' memory!
user_prompt = st.text_input(
    "What do you want to see?", 
    value=st.session_state.current_prompt,
    placeholder="e.g., A futuristic Indian city at night"
)

# New Negative Prompt Box
negative_prompt = st.text_input(
    "Negative Prompt (What to AVOID):", 
    placeholder="e.g., blurry, text, ugly, low quality, distorted"
)

# --- STYLE & SIZE CONTROLS ---
style = st.radio("Choose a Style:", ["None", "Cyberpunk", "Anime", "Photorealistic", "Watercolor"], horizontal=True)
size = st.radio("Choose a Size:", ["Square (1024x1024)", "Portrait (896x1152)", "Landscape (1152x896)"], horizontal=True)

if size == "Square (1024x1024)": width, height = 1024, 1024
elif size == "Portrait (896x1152)": width, height = 896, 1152
else: width, height = 1152, 896

# --- GENERATE BUTTON ---
if st.button("Generate Image 🚀"):
    if user_prompt:
        with st.spinner("Asking the AI to paint... this might take a few seconds ⏳"):
            try:
                # Pass all 5 arguments to the API
                image_bytes = generate_image(user_prompt, style, width, height, negative_prompt)
                
                st.image(image_bytes, caption=f"Prompt: '{user_prompt}' | Style: {style}")
                st.success("Boom! Here is your image.")
                
                st.download_button(label="Download Image 💾", data=image_bytes, file_name="my_ai_art.png", mime="image/png")
                
                # Save this successfully generated image to our Gallery History!
                st.session_state.history.append({
                    "prompt": user_prompt,
                    "style": style,
                    "image": image_bytes
                })
                
            except Exception as e:
                st.error(f"Uh oh, something went wrong: {e}")
    else:
        st.warning("Please enter a prompt first!")

# --- THE GALLERY (PROMPT HISTORY) ---
if st.session_state.history:
    st.divider()
    st.subheader("🕰️ Your Session Gallery")
    
    # Create a 2-column grid for the gallery
    cols = st.columns(2)
    
    # Reverse the history so the newest images show up first!
    for index, item in enumerate(reversed(st.session_state.history)):
        with cols[index % 2]:
            st.image(item["image"], caption=f"{item['style']}: {item['prompt']}")