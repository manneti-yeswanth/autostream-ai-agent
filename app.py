import streamlit as st
import json

# ---------- LOAD KNOWLEDGE ----------
with open("knowledge.json", "r") as f:
    knowledge = json.load(f)

# ---------- SESSION ----------
if "messages" not in st.session_state:
    st.session_state.messages = []
    st.session_state.lead_done = False
    st.session_state.last_intent = None

# ---------- INTENT ----------
def detect_intent(text):
    text = text.lower()

    # 🔥 HIGH INTENT FIRST
    if any(w in text for w in [
        "buy", "subscribe", "want", "interested",
        "take", "choose", "yes", "i want"
    ]):
        return "high_intent"

    elif any(w in text for w in ["hi", "hello", "hey", "hlo"]):
        return "greeting"

    elif any(w in text for w in ["price", "pricing", "cost", "plans", "plan"]):
        return "pricing"

    elif "feature" in text:
        return "features"

    elif any(w in text for w in ["refund", "policy", "support"]):
        return "policy"

    else:
        return "unknown"

# ---------- RESPONSE ----------
def get_response(user_input):
    intent = detect_intent(user_input)
    st.session_state.last_intent = intent  # 🔥 STORE INTENT

    if intent == "greeting":
        return "Hello! Ask me about pricing, features, or plans."

    elif intent == "pricing":
        return f"""
Here are our plans:

• {knowledge['pricing']['basic']}

• {knowledge['pricing']['pro']}
"""

    elif intent == "features":
        return """AutoStream offers:
• AI video editing
• 4K export
• Automatic captions
• Content automation"""

    elif intent == "policy":
        return f"""
{knowledge['policies']['refund']}
{knowledge['policies']['support']}
"""

    elif intent == "high_intent":
        return "Great choice! Let’s get you started 👇"

    elif user_input.lower() in ["ok", "okay"]:
        return "Would you like pricing, features, or to start a plan?"

    else:
        return "I can help with pricing, features, or plans."

# ---------- UI ----------
st.set_page_config(page_title="AutoStream AI Agent", layout="centered")

st.title("🤖 AutoStream AI Agent")
st.caption("Social-to-Lead Conversational Agent")

# ---------- CHAT DISPLAY ----------
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---------- INPUT ----------
user_input = st.chat_input("Type your message...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    response = get_response(user_input)

    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)

# ---------- LEAD CAPTURE (FIXED) ----------
if st.session_state.get("last_intent") == "high_intent" and not st.session_state.lead_done:

    st.subheader("📌 Enter your details")

    name = st.text_input("Name")
    email = st.text_input("Email")
    platform = st.selectbox("Platform", ["YouTube", "Instagram", "Other"])

    if st.button("Submit"):
        if name and email and platform:
            st.success(f"✅ Lead captured: {name}, {email}, {platform}")
            st.session_state.lead_done = True
        else:
            st.warning("Please fill all fields")