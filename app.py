import streamlit as st
from difflib import SequenceMatcher

DATASET = [
    {
        "question": "What does the eligibility verification agent (EVA) do?",
        "answer": "EVA automates the process of verifying a patient’s eligibility and benefits information in real-time, eliminating manual data entry errors and reducing claim rejections."
    },
    {
        "question": "What does the claims processing agent (CAM) do?",
        "answer": "CAM streamlines the submission and management of claims, improving accuracy, reducing manual intervention, and accelerating reimbursements."
    },
    {
        "question": "How does the payment posting agent (PHIL) work?",
        "answer": "PHIL automates the posting of payments to patient accounts, ensuring fast, accurate reconciliation of payments and reducing administrative burden."
    },
    {
        "question": "Tell me about Thoughtful AI's Agents.",
        "answer": "Thoughtful AI provides a suite of AI-powered automation agents designed to streamline healthcare processes. These include Eligibility Verification (EVA), Claims Processing (CAM), and Payment Posting (PHIL), among others."
    },
    {
        "question": "What are the benefits of using Thoughtful AI's agents?",
        "answer": "Using Thoughtful AI's Agents can significantly reduce administrative costs, improve operational efficiency, and reduce errors in critical processes like claims management and payment posting."
    }
]

SIMILARITY_THRESHOLD = 0.55

def similarity(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()

def get_best_answer(user_input):
    best_score = 0
    best_answer = None

    for item in DATASET:
        score = similarity(user_input, item["question"])
        if score > best_score:
            best_score = score
            best_answer = item["answer"]

    if best_score >= SIMILARITY_THRESHOLD:
        return best_answer

    return None

st.set_page_config(page_title="Thoughtful AI Support Agent")

st.title("🤖 Thoughtful AI Support Agent")
st.write("Ask a question about Thoughtful AI's agents.")

user_input = st.text_input("Your question")

if user_input:
    try:
        response = get_best_answer(user_input)
        if response:
            st.success(response)
        else:
            st.info(
                "I'm here to help with questions about Thoughtful AI. "
                "Try asking about EVA, CAM, or PHIL."
            )
    except Exception:
        st.error("An unexpected error occurred. Please try again.")