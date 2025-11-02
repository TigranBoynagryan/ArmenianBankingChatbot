# try:
#     import streamlit as st
# except Exception as e:
#     raise RuntimeError(
#         "Streamlit is required. Install with `pip install -r frontend/requirements.txt`. Original error: " + str(e))
#
# import hashlib
# import json
# import os
# import random
# import time
# import smtplib
# import ssl
# from email.message import EmailMessage
#
# st.set_page_config(page_title="Armenian Banking Chatbot", page_icon="🏦", layout="centered")
#
# # ---------- Helpers ----------
# USERS_FILE = "users.json"
#
#
# def load_users():
#     if os.path.exists(USERS_FILE):
#         with open(USERS_FILE, "r") as f:
#             return json.load(f)
#     return {}
#
#
# def save_users(users):
#     with open(USERS_FILE, "w") as f:
#         json.dump(users, f)
#
#
# def hash_password(password):
#     return hashlib.sha256(password.encode()).hexdigest()
#
#
# def check_credentials(email, password):
#     users = load_users()
#     return email in users and users[email]["password"] == hash_password(password)
#
#
# def send_2fa_email(to_email: str, code: str):
#     smtp_server = os.getenv("SMTP_SERVER")
#
#     # Development/Demo mode - no SMTP configured
#     if not smtp_server:
#         return True, "demo_mode"
#
#     smtp_port = int(os.getenv("SMTP_PORT", "465"))
#     smtp_user = os.getenv("SMTP_USER")
#     smtp_pass = os.getenv("SMTP_PASS")
#     from_addr = os.getenv("FROM_ADDR", smtp_user)
#
#     if not smtp_user or not smtp_pass:
#         return False, "SMTP configuration incomplete"
#
#     msg = EmailMessage()
#     msg["Subject"] = "Your 2FA code"
#     msg["From"] = from_addr
#     msg["To"] = to_email
#     msg.set_content(f"Your 2FA code is: {code}\n\nIf you did not request this, ignore this email.")
#
#     try:
#         if smtp_port == 465:
#             context = ssl.create_default_context()
#             with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context, timeout=10) as server:
#                 server.login(smtp_user, smtp_pass)
#                 server.send_message(msg)
#         else:
#             with smtplib.SMTP(smtp_server, smtp_port, timeout=10) as server:
#                 server.ehlo()
#                 server.starttls(context=ssl.create_default_context())
#                 server.ehlo()
#                 server.login(smtp_user, smtp_pass)
#                 server.send_message(msg)
#         return True, "Email sent"
#     except smtplib.SMTPAuthenticationError as e:
#         return False, f"Authentication failed: {str(e)}"
#     except smtplib.SMTPException as e:
#         return False, f"SMTP error: {str(e)}"
#     except Exception as e:
#         return False, f"Unexpected error: {str(e)}"
#
#
# # ---------- CSS ----------
# st.markdown("""
#     <style>
#     .stApp { background: #ffffff; }
#     div[data-testid="stMarkdownContainer"] h1 {
#         font-size: 1.4rem;
#         font-weight: 600;
#         color: #0b2144;
#         text-align: center;
#         margin-bottom: 1.5rem;
#     }
#     .stTextInput>div>div>input {
#         background-color: #f7faff;
#         border-radius: 8px;
#         border: 1px solid #dbeafc;
#         padding: 0.6rem;
#         font-size: 0.95rem;
#         color: #1a1a1a !important;
#     }
#     .stTextInput>div>div>input::placeholder {
#         color: #999999 !important;
#     }
#     .stButton>button {
#         background: #0b6ef6 !important;
#         color: white !important;
#         font-weight: 600;
#         border: none !important;
#         border-radius: 8px !important;
#         height: 2.4rem;
#         font-size: 0.95rem;
#         width: 100%;
#     }
#     .stButton>button:hover {
#         background: #085ed1 !important;
#     }
#     div[data-testid="stVerticalBlock"] > div:has(p) {
#         text-align: center;
#         font-size: 0.85rem;
#         margin-top: 0.9rem;
#         color: #333333;
#     }
#     /* Make success/info/warning messages more visible */
#     .stAlert {
#         background-color: rgba(255, 255, 255, 0.95) !important;
#     }
#     div[data-baseweb="notification"] {
#         background-color: rgba(255, 255, 255, 0.95) !important;
#     }
#     /* Info box text (for 2FA codes) */
#     .stAlert > div {
#         color: #1a1a1a !important;
#     }
#     /* Success message text */
#     .stSuccess > div {
#         color: #0d5e2a !important;
#     }
#     /* Warning message text */
#     .stWarning > div {
#         color: #8a4000 !important;
#     }
#     /* Error message text */
#     .stError > div {
#         color: #a00000 !important;
#     }
#     /* Code blocks (for verification codes) */
#     code {
#         background-color: #f0f0f0 !important;
#         color: #0b2144 !important;
#         padding: 0.2rem 0.4rem !important;
#         border-radius: 4px !important;
#         font-size: 1.1rem !important;
#         font-weight: 700 !important;
#     }
#     /* Regular text */
#     p, span, div {
#         color: #1a1a1a !important;
#     }
#     </style>
# """, unsafe_allow_html=True)
#
#
# # ---------- Registration ----------
# def register_user(email, password):
#     users = load_users()
#     if email in users:
#         return False, "Email already registered."
#     users[email] = {"password": hash_password(password)}
#     save_users(users)
#     return True, "Registration successful!"
#
#
# # ---------- Navigation helpers ----------
# STEPS = ["login", "register", "2fa"]
#
#
# def current_step():
#     return st.session_state.get("auth_step", "login")
#
#
# def set_step(step: str):
#     st.session_state["auth_step"] = step
#
#
# def step_index(step: str):
#     try:
#         return STEPS.index(step)
#     except ValueError:
#         return 0
#
#
# def nav_back():
#     idx = step_index(current_step())
#     if idx > 0:
#         set_step(STEPS[idx - 1])
#
#
# def nav_forward():
#     idx = step_index(current_step())
#     if idx < len(STEPS) - 1:
#         set_step(STEPS[idx + 1])
#
#
# def render_nav_buttons():
#     step = current_step()
#     col1, col2 = st.columns([1, 1])
#     back_key = f"back_nav_{step}"
#     forward_key = f"forward_nav_{step}"
#     with col1:
#         if st.button("◀ Back", key=back_key):
#             nav_back()
#             st.experimental_rerun()
#     with col2:
#         if st.button("Forward ▶", key=forward_key):
#             nav_forward()
#             st.experimental_rerun()
#
#
# # ---------- Pages ----------
# def login_page():
#     st.title("🏦 Armenian Banking Chatbot — Login")
#
#     email = st.text_input("Email", placeholder="Enter your email", key="login_email")
#     password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")
#
#     if st.button("Login", key="login_submit", use_container_width=True):
#         if check_credentials(email, password):
#             st.session_state["pending_2fa_user"] = email
#             code = str(random.randint(100000, 999999))
#             st.session_state["2fa_code"] = code
#
#             sent, msg = send_2fa_email(email, code)
#             if msg == "demo_mode":
#                 st.success("✅ 2FA code generated successfully!")
#                 st.info(f"🔐 **Demo Mode** - Your verification code: `{code}`")
#             elif sent:
#                 st.success("A 2FA code was sent to your email.")
#             else:
#                 st.warning(f"Could not send email: {msg}")
#                 st.info(f"Your 2FA code is: **{code}**")
#
#             set_step("2fa")
#             time.sleep(1.0)
#             st.experimental_rerun()
#         else:
#             st.error("Invalid email or password")
#
#     st.write("Don't have an account?")
#     if st.button("Register here", key="go_register", use_container_width=True):
#         set_step("register")
#         st.experimental_rerun()
#
#     render_nav_buttons()
#
#
# def register_page():
#     st.title("🏦 Armenian Banking Chatbot — Register")
#
#     email = st.text_input("Email", placeholder="Enter your email", key="reg_email")
#     password = st.text_input("Password", type="password", placeholder="Create a strong password", key="reg_password")
#
#     if st.button("Sign Up", key="reg_submit", use_container_width=True):
#         ok, msg = register_user(email, password)
#         if ok:
#             st.success(msg)
#             set_step("login")
#             time.sleep(1.0)
#             st.experimental_rerun()
#         else:
#             st.error(msg)
#
#     st.write("Already have an account?")
#     if st.button("Back to Login", key="back_login", use_container_width=True):
#         set_step("login")
#         st.experimental_rerun()
#
#     render_nav_buttons()
#
#
# def two_factor_page():
#     st.title("🏦 Armenian Banking Chatbot — 2FA")
#     code_input = st.text_input("Enter 6-digit code", placeholder="e.g. 123456", key="2fa_input")
#
#     if st.button("Verify", key="verify_2fa", use_container_width=True):
#         if code_input == st.session_state.get("2fa_code"):
#             st.session_state["authenticated"] = True
#             st.session_state["user"] = st.session_state["pending_2fa_user"]
#             st.success("✅ Login successful!")
#             time.sleep(1.0)
#             st.switch_page("pages/home_page.py")
#         else:
#             st.error("Incorrect code. Please try again.")
#
#     if st.button("Resend Code", key="resend_2fa", use_container_width=True):
#         pending = st.session_state.get("pending_2fa_user")
#         if pending:
#             code = str(random.randint(100000, 999999))
#             st.session_state["2fa_code"] = code
#             sent, msg = send_2fa_email(pending, code)
#             if msg == "demo_mode":
#                 st.success("✅ New code generated!")
#                 st.info(f"🔐 **Demo Mode** - Your verification code: `{code}`")
#             elif sent:
#                 st.success("A new 2FA code was sent to your email.")
#             else:
#                 st.warning(f"Could not send email: {msg}")
#                 st.info(f"Your 2FA code is: **{code}**")
#
#     render_nav_buttons()
#
#
# # ---------- Routing ----------
# if "authenticated" not in st.session_state:
#     st.session_state["authenticated"] = False
# if "auth_step" not in st.session_state:
#     st.session_state["auth_step"] = "login"
#
# if st.session_state["authenticated"]:
#     st.switch_page("pages/home_page.py")
# else:
#     step = current_step()
#     if step == "login":
#         login_page()
#     elif step == "register":
#         register_page()
#     elif step == "2fa":
#         two_factor_page()
#     else:
#         set_step("login")
#         st.experimental_rerun()

try:
    import streamlit as st
except Exception as e:
    raise RuntimeError(
        "Streamlit is required. Install with `pip install -r frontend/requirements.txt`. Original error: " + str(e))

import hashlib
import json
import os
import random
import time
import smtplib
import ssl
from email.message import EmailMessage
# from init_app import initialize_application, check_environment

st.set_page_config(page_title="Armenian Banking Chatbot", page_icon="🏦", layout="centered")

# try:
#     initialize_application()
#     check_environment()
# except Exception as e:
#     st.error(f"❌ Application initialization failed: {e}")
#     st.stop()

# ---------- Helpers ----------
USERS_FILE = "users.json"


def load_users():
    if os.path.exists(USERS_FILE):
        with open(USERS_FILE, "r") as f:
            return json.load(f)
    return {}


def save_users(users):
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def check_credentials(email, password):
    users = load_users()
    return email in users and users[email]["password"] == hash_password(password)


def send_2fa_email(to_email: str, code: str):
    smtp_server = os.getenv("SMTP_SERVER")

    # Development/Demo mode - no SMTP configured
    if not smtp_server:
        return True, "demo_mode"

    smtp_port = int(os.getenv("SMTP_PORT", "465"))
    smtp_user = os.getenv("SMTP_USER")
    smtp_pass = os.getenv("SMTP_PASS")
    from_addr = os.getenv("FROM_ADDR", smtp_user)

    if not smtp_user or not smtp_pass:
        return False, "SMTP configuration incomplete"

    msg = EmailMessage()
    msg["Subject"] = "Your 2FA code"
    msg["From"] = from_addr
    msg["To"] = to_email
    msg.set_content(f"Your 2FA code is: {code}\n\nIf you did not request this, ignore this email.")

    try:
        if smtp_port == 465:
            context = ssl.create_default_context()
            with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context, timeout=10) as server:
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        else:
            with smtplib.SMTP(smtp_server, smtp_port, timeout=10) as server:
                server.ehlo()
                server.starttls(context=ssl.create_default_context())
                server.ehlo()
                server.login(smtp_user, smtp_pass)
                server.send_message(msg)
        return True, "Email sent"
    except smtplib.SMTPAuthenticationError as e:
        return False, f"Authentication failed: {str(e)}"
    except smtplib.SMTPException as e:
        return False, f"SMTP error: {str(e)}"
    except Exception as e:
        return False, f"Unexpected error: {str(e)}"


# ---------- CSS ----------
st.markdown("""
    <style>
    .stApp { background: #ffffff; }
    div[data-testid="stMarkdownContainer"] h1 {
        font-size: 1.4rem;
        font-weight: 600;
        color: #0b2144;
        text-align: center;
        margin-bottom: 1.5rem;
    }
    .stTextInput>div>div>input {
        background-color: #f7faff;
        border-radius: 8px;
        border: 1px solid #dbeafc;
        padding: 0.6rem;
        font-size: 0.95rem;
        color: #1a1a1a !important;
    }
    .stTextInput>div>div>input::placeholder {
        color: #999999 !important;
    }
    .stButton>button {
        background: #0b6ef6 !important;
        color: white !important;
        font-weight: 600;
        border: none !important;
        border-radius: 8px !important;
        height: 2.4rem;
        font-size: 0.95rem;
        width: 100%;
    }
    .stButton>button:hover {
        background: #085ed1 !important;
    }
    div[data-testid="stVerticalBlock"] > div:has(p) {
        text-align: center;
        font-size: 0.85rem;
        margin-top: 0.9rem;
        color: #333333;
    }
    /* Make success/info/warning messages more visible */
    .stAlert {
        background-color: rgba(255, 255, 255, 0.95) !important;
    }
    div[data-baseweb="notification"] {
        background-color: rgba(255, 255, 255, 0.95) !important;
    }
    /* Info box text (for 2FA codes) */
    .stAlert > div {
        color: #1a1a1a !important;
    }
    /* Success message text */
    .stSuccess > div {
        color: #0d5e2a !important;
    }
    /* Warning message text */
    .stWarning > div {
        color: #8a4000 !important;
    }
    /* Error message text */
    .stError > div {
        color: #a00000 !important;
    }
    /* Code blocks (for verification codes) */
    code {
        background-color: #f0f0f0 !important;
        color: #0b2144 !important;
        padding: 0.2rem 0.4rem !important;
        border-radius: 4px !important;
        font-size: 1.1rem !important;
        font-weight: 700 !important;
    }
    /* Regular text */
    p, span, div {
        color: #1a1a1a !important;
    }
    </style>
""", unsafe_allow_html=True)


# ---------- Registration ----------
def register_user(email, password):
    users = load_users()
    if email in users:
        return False, "Email already registered."
    users[email] = {"password": hash_password(password)}
    save_users(users)
    return True, "Registration successful!"


# ---------- Navigation helpers ----------
STEPS = ["login", "register", "2fa"]


def current_step():
    return st.session_state.get("auth_step", "login")


def set_step(step: str):
    st.session_state["auth_step"] = step


def step_index(step: str):
    try:
        return STEPS.index(step)
    except ValueError:
        return 0


def nav_back():
    idx = step_index(current_step())
    if idx > 0:
        set_step(STEPS[idx - 1])


def nav_forward():
    idx = step_index(current_step())
    if idx < len(STEPS) - 1:
        set_step(STEPS[idx + 1])


def render_nav_buttons():
    step = current_step()
    col1, col2 = st.columns([1, 1])
    back_key = f"back_nav_{step}"
    forward_key = f"forward_nav_{step}"
    with col1:
        if st.button("◀ Back", key=back_key):
            nav_back()
            st.rerun()  # Changed from st.experimental_rerun()
    with col2:
        if st.button("Forward ▶", key=forward_key):
            nav_forward()
            st.rerun()  # Changed from st.experimental_rerun()


# ---------- Pages ----------
def login_page():
    st.title("🏦 Armenian Banking Chatbot — Login")

    email = st.text_input("Email", placeholder="Enter your email", key="login_email")
    password = st.text_input("Password", type="password", placeholder="Enter your password", key="login_password")

    if st.button("Login", key="login_submit", use_container_width=True):
        if check_credentials(email, password):
            st.session_state["pending_2fa_user"] = email
            code = str(random.randint(100000, 999999))
            st.session_state["2fa_code"] = code

            sent, msg = send_2fa_email(email, code)
            if msg == "demo_mode":
                st.success("✅ 2FA code generated successfully!")
                st.info(f"🔐 **Demo Mode** - Your verification code: `{code}`")
            elif sent:
                st.success("A 2FA code was sent to your email.")
            else:
                st.warning(f"Could not send email: {msg}")
                st.info(f"Your 2FA code is: **{code}**")

            set_step("2fa")
            time.sleep(2.5)
            st.rerun()  # Changed from st.experimental_rerun()
        else:
            st.error("Invalid email or password")

    st.write("Don't have an account?")
    if st.button("Register here", key="go_register", use_container_width=True):
        set_step("register")
        st.rerun()  # Changed from st.experimental_rerun()

    render_nav_buttons()


# def register_page():
#     st.title("🏦 Armenian Banking Chatbot — Register")
#
#     email = st.text_input("Email", placeholder="Enter your email", key="reg_email")
#     password = st.text_input("Password", type="password", placeholder="Create a strong password", key="reg_password")
#
#     if st.button("Sign Up", key="reg_submit", use_container_width=True):
#         ok, msg = register_user(email, password)
#         if ok:
#             st.success(msg)
#             set_step("login")
#             time.sleep(1.0)
#             st.rerun()  # Changed from st.experimental_rerun()
#         else:
#             st.error(msg)
#
#     st.write("Already have an account?")
#     if st.button("Back to Login", key="back_login", use_container_width=True):
#         set_step("login")
#         st.rerun()  # Changed from st.experimental_rerun()
#
#     render_nav_buttons()

def register_page():
    st.title("🏦 Armenian Banking Chatbot — Register")

    email = st.text_input("Email", placeholder="Enter your email", key="reg_email")
    password = st.text_input("Password", type="password", placeholder="Create a strong password", key="reg_password")
    confirm_password = st.text_input("Confirm Password", type="password", placeholder="Re-enter your password", key="reg_confirm_password")

    if st.button("Sign Up", key="reg_submit", use_container_width=True):
        # Validation checks
        if not email or not password or not confirm_password:
            st.error("All fields are required")
        elif password != confirm_password:
            st.error("❌ Passwords do not match")
        elif len(password) < 6:
            st.warning("⚠️ Password should be at least 6 characters long")
        else:
            ok, msg = register_user(email, password)
            if ok:
                st.success(msg)
                set_step("login")
                time.sleep(1.0)
                st.rerun()
            else:
                st.error(msg)

    st.write("Already have an account?")
    if st.button("Back to Login", key="back_login", use_container_width=True):
        set_step("login")
        st.rerun()

    render_nav_buttons()


def two_factor_page():
    st.title("🏦 Armenian Banking Chatbot — 2FA")
    code_input = st.text_input("Enter 6-digit code", placeholder="e.g. 123456", key="2fa_input")

    if st.button("Verify", key="verify_2fa", use_container_width=True):
        if code_input == st.session_state.get("2fa_code"):
            st.session_state["authenticated"] = True
            st.session_state["user"] = st.session_state["pending_2fa_user"]
            st.success("✅ Login successful!")
            time.sleep(1.0)
            st.switch_page("pages/home_page.py")
        else:
            st.error("Incorrect code. Please try again.")

    if st.button("Resend Code", key="resend_2fa", use_container_width=True):
        pending = st.session_state.get("pending_2fa_user")
        if pending:
            code = str(random.randint(100000, 999999))
            st.session_state["2fa_code"] = code
            sent, msg = send_2fa_email(pending, code)
            if msg == "demo_mode":
                st.success("✅ New code generated!")
                st.info(f"🔐 **Demo Mode** - Your verification code: `{code}`")
            elif sent:
                st.success("A new 2FA code was sent to your email.")
            else:
                st.warning(f"Could not send email: {msg}")
                st.info(f"Your 2FA code is: **{code}**")

    render_nav_buttons()


# ---------- Routing ----------
if "authenticated" not in st.session_state:
    st.session_state["authenticated"] = False
if "auth_step" not in st.session_state:
    st.session_state["auth_step"] = "login"

if st.session_state["authenticated"]:
    st.switch_page("pages/home_page.py")
else:
    step = current_step()
    if step == "login":
        login_page()
    elif step == "register":
        register_page()
    elif step == "2fa":
        two_factor_page()
    else:
        set_step("login")
        st.rerun()  # Changed from st.experimental_rerun()
