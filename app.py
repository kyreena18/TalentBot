import streamlit as st
import re
import pandas as pd

st.set_page_config(page_title="TalentScout Hiring Assistant", layout="centered")

st.title("💼 TalentScout Hiring Assistant")
st.markdown("AI-powered candidate screening assistant")

# ---------------- SESSION ----------------
if "step" not in st.session_state:
    st.session_state.step = 0

if "data" not in st.session_state:
    st.session_state.data = {}

if "chat" not in st.session_state:
    st.session_state.chat = []

# ---------------- QUESTIONS ----------------
questions = [
    "👋 Hello! Welcome to TalentScout.\n\nWhat is your full name?",
    "📧 Please enter your email address:",
    "📱 Please enter your phone number:",
    "💼 How many years of experience do you have?",
    "🎯 What position are you applying for?",
    "📍 What is your current location?",
    "🧠 Please list your tech stack (e.g., Python, Django, MySQL):"
]

# ---------------- VALIDATION ----------------
def validate_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def validate_phone(phone):
    return phone.isdigit() and len(phone) >= 10

# ---------------- QUESTION GENERATOR ----------------
def generate_questions(tech_stack):
    techs = [t.strip() for t in tech_stack.split(",")]

    output = ""
    for tech in techs:
        output += f"\n🔹 **{tech}**\n"
        output += f"1. Explain how {tech} works in real-world applications.\n"
        output += f"2. What are common performance issues in {tech} and how do you fix them?\n"
        output += f"3. Describe a project where you used {tech}.\n"
        output += f"4. What are best practices when working with {tech}?\n"
        output += f"5. How would you debug a failure in {tech}?\n"

    return output

# ---------------- DISPLAY CHAT ----------------
for msg in st.session_state.chat:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

# ---------------- INPUT ----------------
user_input = st.chat_input("Type your response...")

if user_input:

    if user_input.lower() in ["bye", "exit", "quit"]:
        st.chat_message("assistant").write(
            "✅ Thank you! Our team will contact you soon."
        )
        st.stop()

    st.session_state.chat.append({"role": "user", "content": user_input})

    step = st.session_state.step
    valid = True

    # -------- VALIDATION --------
    if step == 1 and not validate_email(user_input):
        bot_reply = "⚠️ Please enter a valid email address."
        valid = False

    elif step == 2 and not validate_phone(user_input):
        bot_reply = "⚠️ Please enter a valid phone number (digits only)."
        valid = False

    if valid:
        # Save data
        keys = ["name", "email", "phone", "experience", "role", "location", "tech_stack"]
        st.session_state.data[keys[step]] = user_input

        st.session_state.step += 1

        if st.session_state.step < len(questions):
            bot_reply = questions[st.session_state.step]

        else:
            tech_stack = st.session_state.data["tech_stack"]

            bot_reply = f"""
✅ **Profile Summary**

👤 Name: {st.session_state.data['name']}  
📧 Email: {st.session_state.data['email']}  
📱 Phone: {st.session_state.data['phone']}  
💼 Experience: {st.session_state.data['experience']}  
🎯 Role: {st.session_state.data['role']}  
📍 Location: {st.session_state.data['location']}  

---

🧠 **Technical Questions**

{generate_questions(tech_stack)}

🎉 Thank you! Our recruitment team will review your profile.
"""

            # Save as CSV
            df = pd.DataFrame([st.session_state.data])
            df.to_csv("candidate_data.csv", index=False)

            st.download_button(
                "⬇️ Download Your Data",
                df.to_csv(index=False),
                file_name="candidate_data.csv",
                mime="text/csv"
            )

    st.session_state.chat.append({"role": "assistant", "content": bot_reply})

    with st.chat_message("assistant"):
        st.write(bot_reply)