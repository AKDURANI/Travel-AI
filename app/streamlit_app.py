import streamlit as st
import requests
import datetime

BASE_URL = "http://localhost:8000"  # Backend endpoint

st.set_page_config(
    page_title="🌍 AI Travel Planner",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main {
        background-color: #f8f9fa;
    }
    .stTextInput > div > div > input {
        border-radius: 10px;
        padding: 10px;
    }
    .stButton > button {
        border-radius: 10px;
        width: 100%;
        background-color: #007bff;
        color: white;
        font-weight: bold;
    }
    .stButton > button:hover {
        background-color: #0056b3;
        color: white;
    }
    .result-card {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        margin-top: 20px;
    }
    h1 {
        color: #2c3e50;
        text-align: center;
    }
    h2 {
        color: #34495e;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/201/201623.png", width=100)
    st.title("AI Travel Planner")
    st.markdown("---")
    st.markdown("### 🛠️ How it works")
    st.info(
        "1. Enter your destination and duration.\n"
        "2. Our AI agent searches for flights, hotels, and attractions.\n"
        "3. Get a detailed itinerary and cost breakdown."
    )
    st.markdown("---")
    st.markdown("Made with ❤️ by Agentic AI")

# Main Content
st.title("🌍 Plan Your Dream Trip")
st.markdown("#### Let AI design your perfect itinerary in seconds.")

# Input Section
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    with st.form(key="query_form", clear_on_submit=False):
        user_input = st.text_input("Where do you want to go?", placeholder="e.g. Plan your trip")
        submit_button = st.form_submit_button("🚀 Generate Plan")

if submit_button and user_input.strip():
    try:
        with st.spinner("🤖 AI is gathering travel details... This may take a moment."):
            payload = {"question": user_input}
            response = requests.post(f"{BASE_URL}/query", json=payload)

        if response.status_code == 200:
            answer = response.json().get("answer", "No answer returned.")
            
            # Display Result in a nice card
            st.markdown('<div class="result-card">', unsafe_allow_html=True)
            
            st.markdown(f"## 🗺️ Your Trip to {user_input}")
            st.caption(f"Generated on {datetime.datetime.now().strftime('%Y-%m-%d at %H:%M')}")
            st.markdown("---")
            st.markdown(answer)
            
            st.markdown('</div>', unsafe_allow_html=True)
            
            st.success("✅ Trip plan generated successfully!")
        else:
            st.error(f"❌ Bot failed to respond: {response.text}")

    except Exception as e:
        st.error(f"❌ An error occurred: {str(e)}")