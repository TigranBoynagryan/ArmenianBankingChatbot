import streamlit as st
import time
import random

st.set_page_config(page_title="Armenian Banking Assistant", page_icon="🏦", layout="wide")

if "authenticated" not in st.session_state or not st.session_state["authenticated"]:
    st.warning("You must log in first!")
    st.switch_page("streamlit_app.py")

# Initialize chat messages
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! I'm your Armenian Banking Assistant. How can I help you today?",
            "timestamp": time.time()
        }
    ]


# Predefined responses for Armenian banking context
def get_bot_response(user_input: str) -> str:
    responses = {
        "exchange": "Current exchange rates: USD/AMD 395-405, EUR/AMD 430-445, RUB/AMD 3.8-4.2",
        "bank": "Major Armenian banks include Ameriabank, ACBA-Credit Agricole, Ardshinbank, and VIVA-MTS Bank. What would you like to know?",
        "account": "To check your account status, please visit your bank's mobile app or online portal. I can help you with general information though!",
        "loan": "Armenian banks offer various loan products with competitive rates. Would you like information about specific loan types?",
        "default": "I can help you with information about Armenian banks, exchange rates, loan products, and more. What interests you?"
    }

    user_lower = user_input.lower()
    if "exchange" in user_lower or "rate" in user_lower:
        return responses["exchange"]
    elif "bank" in user_lower:
        return responses["bank"]
    elif "account" in user_lower:
        return responses["account"]
    elif "loan" in user_lower:
        return responses["loan"]
    else:
        return responses["default"]


# CSS Styling
st.markdown("""
    <style>
    /* Lighter background gradient */
    .stApp {
        background: linear-gradient(135deg, #ffffff 0%, #f0f4f8 100%);
    }

    /* Header styling */
    div[data-testid="stHeader"] {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-bottom: 1px solid #e0e0e0;
    }

    /* Chat container */
    .chat-container {
        background: white;
        border-radius: 12px;
        border: 1px solid #e0e0e0;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        padding: 1.5rem;
        margin-bottom: 1rem;
        max-height: 600px;
        overflow-y: auto;
    }

    /* Message styling */
    .user-message {
        background: #0b6ef6;
        color: white;
        padding: 0.75rem 1rem;
        border-radius: 12px;
        border-bottom-right-radius: 4px;
        margin: 0.5rem 0;
        max-width: 70%;
        margin-left: auto;
        text-align: right;
    }

    .assistant-message {
        background: #f8f9fa;
        color: #1a1a1a;
        padding: 0.75rem 1rem;
        border-radius: 12px;
        border-bottom-left-radius: 4px;
        margin: 0.5rem 0;
        max-width: 70%;
        border: 1px solid #e9ecef;
    }

    .timestamp {
        font-size: 0.7rem;
        opacity: 0.7;
        margin-top: 0.25rem;
    }

    /* Quick feature buttons */
    .feature-button {
        background: white;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 1rem;
        margin: 0.5rem 0;
        cursor: pointer;
        transition: all 0.2s;
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }

    .feature-button:hover {
        border-color: #0b6ef6;
        box-shadow: 0 2px 8px rgba(11, 110, 246, 0.1);
    }

    .feature-icon {
        font-size: 1.25rem;
    }

    /* Info card */
    .info-card {
        background: white;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 1rem;
        margin-top: 1.5rem;
    }

    /* Input styling */
    .stTextInput>div>div>input {
        background-color: white;
        border-radius: 8px;
        border: 1px solid #dbeafc;
        padding: 0.75rem;
        font-size: 0.95rem;
        color: #1a1a1a !important;
    }

    .stTextInput>div>div>input::placeholder {
        color: #6c757d !important;
    }

    /* Button styling */
    .stButton>button {
        background: #0b6ef6 !important;
        color: white !important;
        font-weight: 600;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.5rem;
    }

    .stButton>button:hover {
        background: #085ed1 !important;
    }

    /* Header text - high contrast */
    h1, h2, h3, h4, h5, h6 {
        color: #0b2144 !important;
    }

    /* Paragraph text - high contrast */
    p, span, div[data-testid="stMarkdownContainer"] {
        color: #212529 !important;
    }

    /* Divider styling */
    hr {
        border-color: #dee2e6 !important;
    }

    /* Ensure all text is readable */
    .stMarkdown, .stText {
        color: #212529 !important;
    }

    /* Column backgrounds */
    div[data-testid="column"] {
        background: rgba(255, 255, 255, 0.6);
        border-radius: 8px;
        padding: 1rem;
    }

    /* Success/info/warning messages */
    .stAlert {
        background-color: rgba(255, 255, 255, 0.95) !important;
    }
    </style>
""", unsafe_allow_html=True)

# Header
col1, col2, col3 = st.columns([3, 1, 1])

with col1:
    st.markdown("### 🏦 Armenian Banking Assistant")
    st.markdown("*Chat with AI about Armenian banks*")

with col2:
    if st.button("🌐 EN/HY"):
        st.info("Language toggle coming soon!")

with col3:
    if st.button("🚪 Logout"):
        st.session_state.clear()
        st.success("You have been logged out.")
        time.sleep(1.0)
        st.switch_page("streamlit_app.py")

st.divider()

# Main layout
col_chat, col_features = st.columns([2, 1])

with col_chat:
    st.markdown("#### 💬 Chat")

    # Display messages
    chat_container = st.container()
    with chat_container:
        for msg in st.session_state.messages:
            if msg["role"] == "user":
                st.markdown(f"""
                    <div class="user-message">
                        <div>{msg['content']}</div>
                        <div class="timestamp">{time.strftime('%I:%M %p', time.localtime(msg['timestamp']))}</div>
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div class="assistant-message">
                        <div>{msg['content']}</div>
                        <div class="timestamp">{time.strftime('%I:%M %p', time.localtime(msg['timestamp']))}</div>
                    </div>
                """, unsafe_allow_html=True)

    # Chat input
    with st.form("chat_form", clear_on_submit=True):
        col_input, col_send = st.columns([5, 1])
        with col_input:
            user_input = st.text_input(
                "Message",
                placeholder="Ask me about Armenian banks...",
                label_visibility="collapsed",
                key="chat_input"
            )
        with col_send:
            submit = st.form_submit_button("📤 Send", use_container_width=True)

    if submit and user_input:
        # Add user message
        st.session_state.messages.append({
            "role": "user",
            "content": user_input,
            "timestamp": time.time()
        })

        # Simulate typing delay
        time.sleep(0.8)

        # Get bot response
        bot_response = get_bot_response(user_input)
        st.session_state.messages.append({
            "role": "assistant",
            "content": bot_response,
            "timestamp": time.time()
        })

        st.rerun()

with col_features:
    st.markdown("#### ⚡ Quick Features")

    quick_features = [
        {"icon": "📈", "label": "Exchange Rates", "prompt": "What are the current exchange rates?"},
        {"icon": "💳", "label": "Bank Information", "prompt": "Tell me about Armenian banks"},
        {"icon": "💰", "label": "Loan Information", "prompt": "What loan products are available?"},
        {"icon": "💬", "label": "Account Status", "prompt": "How can I check my account status?"}
    ]

    for feature in quick_features:
        if st.button(f"{feature['icon']} {feature['label']}", key=feature['label'], use_container_width=True):
            st.session_state.messages.append({
                "role": "user",
                "content": feature["prompt"],
                "timestamp": time.time()
            })

            time.sleep(0.8)
            bot_response = get_bot_response(feature["prompt"])
            st.session_state.messages.append({
                "role": "assistant",
                "content": bot_response,
                "timestamp": time.time()
            })
            st.rerun()

    # Info card
    st.markdown("---")
    st.markdown("#### ℹ️ About This Assistant")
    st.markdown("""
        <div class="info-card">
            <p style="font-size: 0.85rem; color: #495057; line-height: 1.6;">
                This chatbot provides information about Armenian banking services,
                exchange rates, and financial products.
            </p>
        </div>
    """, unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown(f"**Welcome, {st.session_state.get('user', 'Guest')}!** 👋")
