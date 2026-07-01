import google.generativeai as genai
import streamlit as st
from PIL import Image
import io
import os

# ── Configuration & Constants ────────────────────────────────────────────────

# Replace with your actual API Key or use os.getenv("GOOGLE_API_KEY")
API_KEY = "_"
genai.configure(api_key=API_KEY)

SAFETY_FOOTER_EN = "\n\n**⚠️ Note:** Always wear protective gear when handling chemicals. Follow the dosage on the label strictly."
SAFETY_FOOTER_TA = "\n\n**⚠️ குறிப்பு:** மருந்துகளைப் பயன்படுத்தும்போது பாதுகாப்பு உடைகளை அணியுங்கள். பாட்டிலில் உள்ள அளவை சரியாகப் பின்பற்றவும்."

LANG_INSTRUCTIONS = {
    "English": "Provide details in English. Include: Disease Name, Symptoms, and Treatment.",
    "தமிழ் (Tamil)": "விவரங்களை தமிழில் வழங்கவும். உள்ளடக்கம்: நோயின் பெயர், அறிகுறிகள் மற்றும் தீர்வு.",
    "Both / இரண்டும்": "Provide details in both English and Tamil."
}

# ── Helper Functions ──────────────────────────────────────────────────────────

def build_system_prompt(language: str, crop_context: str | None = None) -> str:
    """
    Constructs the system instructions for the Gemini model to define its personality.
    """
    base_prompt = (
        "You are a helpful and expert Tamil Farmer Assistant. "
        "Your goal is to provide accurate agricultural advice to farmers in Tamil Nadu. "
    )
    
    # Set Language instruction
    if "தமிழ்" in language:
        base_prompt += "Respond primarily in Tamil. "
    elif "Both" in language:
        base_prompt += "Respond in both English and Tamil. "
    else:
        base_prompt += "Respond in English. "

    # Add Crop Context if available
    if crop_context:
        base_prompt += f"The farmer is specifically asking about {crop_context}. Focus your advice on this crop."
    
    base_prompt += " Keep answers simple, practical, and culturally relevant to Tamil Nadu farming."
    
    return base_prompt

# ── Main API Functions ────────────────────────────────────────────────────────

def get_gemini_response(user_query: str, language: str, crop_context: str | None = None) -> str:
    """
    Handles text-based chat and returns a response from Gemini.
    """
    try:
        # Use a stable model like 1.5-flash for speed and reliability
        model = genai.GenerativeModel(
            model_name="gemini-3.1-flash-lite-preview",
            system_instruction=build_system_prompt(language, crop_context)
        )

        # Optimization: Limit history to last 6 messages
        history = []
        messages = st.session_state.get("messages", [])
        for msg in messages[-6:-1]: 
            role = "user" if msg["role"] == "user" else "model"
            history.append({"role": role, "parts": [msg["content"]]})

        chat = model.start_chat(history=history)
        response = chat.send_message(user_query)
        
        final_text = response.text
        
        # Auto-append safety footer if chemical names are detected
        chemicals = ["pesticide", "chemical", "ml/l", "மருந்து", "உரம்", "insecticide", "fungicide"]
        if any(keyword in final_text.lower() for keyword in chemicals):
            footer = SAFETY_FOOTER_EN if "English" in language else SAFETY_FOOTER_TA
            if "Both" in language: 
                footer = f"{SAFETY_FOOTER_EN}{SAFETY_FOOTER_TA}"
            final_text += footer
            
        return final_text

    except Exception as e:
        return f"⚠️ Error: {str(e)}"

def analyze_crop_image(img_bytes: bytes, language: str) -> str:
    """
    Analyzes an uploaded image to detect plant diseases.
    """
    try:
        lang_instr = LANG_INSTRUCTIONS.get(language, LANG_INSTRUCTIONS["English"])
        
        prompt = f"""You are a Tamil Nadu Agricultural Pathologist. 
        Analyze the image. If it's a plant, identify it and any diseases.
        Format the output with bold headings.
        {lang_instr}"""

        model = genai.GenerativeModel("gemini-3.1-flash-lite-preview")
        
        # Open and prepare the image
        image = Image.open(io.BytesIO(img_bytes))
        if image.mode != 'RGB':
            image = image.convert('RGB')
            
        response = model.generate_content([prompt, image])
        return response.text

    except Exception as e:
        return f"⚠️ Could not analyse image: {str(e)}"