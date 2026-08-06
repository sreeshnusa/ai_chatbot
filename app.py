import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load environment variables from .env file
load_dotenv()

# Set up page config
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS for Dark Theme & High Contrast Input
custom_css = """
<style>
    /* Global App & Viewport Background */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background-color: #0E1117 !important;
        color: #FFFFFF !important;
    }
    
    /* Ensure default body text is pure bright white */
    p, span, label, h1, h2, h3, h4, h5, h6 {
        color: #FFFFFF !important;
    }

    /* Header title styling */
    .title-text {
        text-align: center;
        color: #00C8FF !important;
        font-size: 2.5rem;
        font-weight: bold;
        margin-bottom: 4px;
    }
    
    .subtitle-text {
        text-align: center;
        color: #A0AAB8 !important;
        font-size: 1.1rem;
        margin-bottom: 25px;
    }

    /* Sidebar Background and text */
    [data-testid="stSidebar"], [data-testid="stSidebar"] > div {
        background-color: #161922 !important;
        border-right: 1px solid #2D2D44 !important;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    /* Sidebar Buttons */
    .stButton > button {
        background-color: #1E1E2F !important;
        color: #00C8FF !important;
        border: 1.5px solid #00C8FF !important;
        border-radius: 8px !important;
        width: 100%;
        font-weight: 600;
        padding: 8px;
    }
    
    .stButton > button:hover {
        background-color: #00C8FF !important;
        color: #0E1117 !important;
    }

    /* Chat message card styling */
    [data-testid="stChatMessage"] {
        background-color: #1E1E2F !important;
        border: 1px solid #2D2D44 !important;
        border-radius: 10px !important;
        padding: 12px !important;
        margin-bottom: 12px !important;
    }

    /* CRITICAL FIX: Sticky Bottom Container Background Override */
    [data-testid="stBottom"], [data-testid="stBottom"] > div, footer, [data-testid="stForm"] {
        background-color: #0E1117 !important;
    }

    /* Chat Input Field Container & Text Area */
    [data-testid="stChatInput"], .stChatInput {
        background-color: #1E1E2F !important;
        border: 1.5px solid #00C8FF !important;
        border-radius: 10px !important;
    }

    [data-testid="stChatInput"] textarea, .stChatInput textarea {
        color: #FFFFFF !important;
        background-color: #1E1E2F !important;
        font-size: 1.05rem !important;
        caret-color: #00C8FF !important;
    }

    [data-testid="stChatInput"] textarea::placeholder, .stChatInput textarea::placeholder {
        color: #8892B0 !important;
    }
</style>
"""
st.markdown(custom_css, unsafe_allow_html=True)

# Read API Key from .env
api_key = os.getenv("GEMINI_API_KEY")

# Check if API Key is missing or default
if not api_key or api_key == "YOUR_API_KEY":
    st.error("API Key not found. Please add it to the .env file.")
    st.stop()

# Initialize the Gemini API client
try:
    client = genai.Client(api_key=api_key)
except Exception as e:
    st.error(f"Failed to initialize Gemini API client: {e}")
    st.stop()

# Initialize session state for storing conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar section
with st.sidebar:
    st.title("Options")
    
    # Button to start a new chat
    if st.button("New Chat"):
        st.session_state.messages = []
        st.success("New chat started!")
        st.rerun()
        
    # Button to clear chat history
    if st.button("Clear Chat History"):
        st.session_state.messages = []
        st.success("Chat history cleared!")
        st.rerun()
        
    st.markdown("---")
    
    # About Section
    st.subheader("About")
    st.write("This chatbot is built using Streamlit and Google's Gemini API.")

# Main page title & subtitle
st.markdown('<h1 class="title-text">🤖 AI Chatbot</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle-text">Ask me anything!</p>', unsafe_allow_html=True)

# Display existing chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User prompt input
user_input = st.chat_input("Type a message...")

if user_input:
    # Display user message in chat
    with st.chat_message("user"):
        st.markdown(user_input)
        
    # Add user message to session state history
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    # Prepare history payload for Gemini API
    formatted_contents = []
    for msg in st.session_state.messages:
        role_name = "user" if msg["role"] == "user" else "model"
        formatted_contents.append(
            types.Content(
                role=role_name,
                parts=[types.Part.from_text(text=msg["content"])]
            )
        )
    
    # Get response from Gemini model with a spinner
    with st.spinner("AI is thinking..."):
        try:
            response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=formatted_contents
            )
            bot_reply = response.text
            
            # Display AI response
            with st.chat_message("assistant"):
                st.markdown(bot_reply)
                
            # Add AI response to session state history
            st.session_state.messages.append({"role": "assistant", "content": bot_reply})
            
        except Exception as err:
            st.error(f"Something went wrong while connecting to Gemini: {err}")
