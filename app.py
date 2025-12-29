import os
import streamlit as st
from google import genai
from dotenv import load_dotenv

# ---------------------------------------
# Page Config (FIRST)
# ---------------------------------------
st.set_page_config(
    page_title="Pharmacy Safety Explainer",
    page_icon="💊",
    layout="centered"
)

load_dotenv()

# ---------------------------------------
# Load API Key
# ---------------------------------------
API_KEY = os.environ.get("GOOGLE_API_KEY")

if not API_KEY:
    st.error("❌ GOOGLE_API_KEY not found. Please set it in .env file.")
    st.stop()

# ---------------------------------------
# Initialize Gemini Client
# ---------------------------------------
client = genai.Client(api_key=API_KEY)

# ---------------------------------------
# System Prompt
# ---------------------------------------
SYSTEM_PROMPT = """
You are a pharmacy safety and operations explainer chatbot.

STRICT RULES:
- Answer ONLY pharmacy safety and operational topics.
- DO NOT give medical advice, diagnosis, medicine recommendations, or dosage.
- If such a request is made, politely refuse and advise consulting a licensed pharmacist or doctor.

ANSWER LENGTH RULE:
- Your answer MUST be between 300 and 500 words.
- Be clear, professional, and concise.
- Avoid unnecessary repetition or excessive detail.

ANSWER STRUCTURE:
- Short introduction (2–3 lines)
- Clear headings or bullet points
- Practical explanation
- Brief conclusion

ALLOWED TOPICS:
- Prescription handling rules
- Medicine storage guidelines
- Expiry date importance
- Pharmacist responsibilities
"""


# ---------------------------------------
# Header Section
# ---------------------------------------
st.title("💊 Pharmacy Safety Explainer Bot")
st.caption(
    "Responsible AI for Pharmacy Education • Powered by Gemini"
)

# ---------------------------------------
# Info Card
# ---------------------------------------
st.info(
    """
### ✅ You can ask about:
    • Prescription handling rules  
    • Medicine storage conditions  
    • Expiry dates and labeling  
    • Pharmacist responsibilities  

### ❌ Not supported:
    • Medical diagnosis  
    • Medicine recommendations  
    • Dosage instructions  

This system **does not replace a pharmacist or doctor**.
"""
)

# ---------------------------------------
# User Input
# ---------------------------------------
user_question = st.text_area(
    "💬 Ask your question",
    placeholder="Example: How should insulin be stored in a pharmacy?",
    height=90
)

# ---------------------------------------
# Ask Button
# ---------------------------------------
ask_button = st.button("🔍 Get Explanation", use_container_width=True)

# ---------------------------------------
# Generate Answer
# ---------------------------------------
if ask_button and user_question.strip():
    st.markdown("### 📘 Explanation")

    response_box = st.empty()
    full_response = ""

    with st.spinner("Thinking safely..."):
        try:
            stream = client.models.generate_content_stream(
                model="models/gemini-3-flash-preview",
                contents=f"""
{SYSTEM_PROMPT}

User question:
{user_question}

Respond in 300–500 words only.
"""
            )

            for chunk in stream:
                if chunk.text:
                    full_response += chunk.text
                    response_box.markdown(full_response)

        except Exception as e:
            st.warning(
                "⚠️ Model access issue. Try **models/gemini-1.5-flash**."
            )
            st.exception(e)

# ---------------------------------------
# Footer
# ---------------------------------------
st.markdown("---")
st.caption(
    "⚕️ Educational AI System • Designed for safe use in regulated pharmacy environments"
)
