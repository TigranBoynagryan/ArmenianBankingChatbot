import os
import sys
import subprocess


def setup_and_run():
    """
    Setup the application and run Streamlit on port 8501 in headless mode.
    """
    print("=" * 60)
    print("Armenian Banking Chatbot - Startup")
    print("=" * 60)

    # Check if users.json exists
    USERS_FILE = "users.json"
    if not os.path.exists(USERS_FILE):
        print(f"\n📝 Creating {USERS_FILE}...")
        import json
        with open(USERS_FILE, "w") as f:
            json.dump({}, f, indent=2)
        print(f"✅ {USERS_FILE} created successfully!")
    else:
        print(f"✅ {USERS_FILE} exists")

    # Check SMTP configuration
    smtp_server = os.getenv("SMTP_SERVER")
    if smtp_server:
        print(f"✅ SMTP configured: {smtp_server}")
    else:
        print("ℹ️  DEMO MODE: 2FA codes will be displayed on screen")

    # Check if requirements are installed
    try:
        import streamlit
        print(f"✅ Streamlit installed: v{streamlit.__version__}")
    except ImportError:
        print("❌ Streamlit not found. Installing requirements...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])

    print("\n" + "=" * 60)
    print("🚀 Starting application on port 8501 (headless mode)...")
    print("=" * 60 + "\n")

    # Run Streamlit with explicit port and headless configuration
    subprocess.run([
        sys.executable,
        "-m",
        "streamlit",
        "run",
        "streamlit_app.py",
        "--server.port",
        "8501",
        "--server.headless",
        "true"
    ])


if __name__ == "__main__":
    setup_and_run()
