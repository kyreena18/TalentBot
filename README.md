# 💼 TalentScout Hiring Assistant Chatbot

## 📌 Project Overview
The TalentScout Hiring Assistant is an AI-powered chatbot designed to streamline the initial screening process of candidates applying for technology roles. The chatbot interacts with users through a conversational interface, collects essential candidate details, and generates technical interview questions based on the candidate’s declared tech stack.

This project demonstrates the use of conversational design, prompt structuring, and intelligent response generation in a recruitment context.

---

## 🎯 Objectives
- Automate initial candidate screening
- Collect structured candidate data
- Generate relevant technical questions dynamically
- Maintain a smooth and coherent conversational flow

---

## ⚙️ Features

### ✅ 1. Conversational Interface
- Built using Streamlit chat UI
- Interactive and user-friendly experience

### ✅ 2. Candidate Information Collection
The chatbot collects:
- Full Name
- Email Address (validated)
- Phone Number (validated)
- Years of Experience
- Desired Position
- Current Location

### ✅ 3. Tech Stack Declaration
- Users provide their technical skills
- Supports multiple technologies (comma-separated)

### ✅ 4. Technical Question Generation
- Generates 3–5 questions per technology
- Covers:
  - Conceptual understanding
  - Real-world applications
  - Debugging and optimization

### ✅ 5. Context Handling
- Maintains conversation state using Streamlit session state
- Ensures step-by-step flow

### ✅ 6. Data Export
- Candidate data stored and downloadable as CSV
- Useful for recruiter analysis

### ✅ 7. Input Validation
- Email format validation
- Phone number validation

---

## 🧠 Prompt Design

The chatbot follows a structured conversational logic inspired by prompt engineering principles:

### 🔹 Information Gathering Prompt
The system collects candidate details sequentially:
- One question at a time
- Prevents overwhelming the user
- Ensures structured data capture

### 🔹 Tech Stack Prompt
Users are asked to specify:
- Programming languages
- Frameworks
- Databases
- Tools

### 🔹 Technical Question Generation Prompt
For each technology:
- 3–5 questions are generated
- Includes conceptual, practical, and scenario-based questions

### 🔹 Fallback Handling
If invalid input is detected:
- The chatbot prompts the user to re-enter correct data

---

## 🏗️ Technical Details

### 🔧 Technologies Used
- Python
- Streamlit
- Pandas

### 🧩 Architecture
- Frontend: Streamlit UI
- Backend Logic: Python functions
- State Management: Streamlit Session State

### 🔄 Workflow
1. User starts chat
2. Chatbot collects details step-by-step
3. Tech stack is collected
4. Questions are generated dynamically
5. Final summary + downloadable data
