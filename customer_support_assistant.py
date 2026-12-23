
# Import required libraries
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load API key from .env
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Configure the Streamlit interface
st.set_page_config(
    page_title="Customer Support Assistant",
    page_icon="🛍️"
)
# Header with two logos
col1, col2, col3 = st.columns([1, 4, 1])

with col1:
    st.image("innomatics_logo.png", width=200)

with col3:
    st.image("svecw_logo.png", width=200)
st.title("🛍️ Customer Support Assistant")
st.caption("Ask questions about products, orders, delivery, returns and refunds.")

if not api_key:
    st.error(
        "API key not found. Add GROQ_API_KEY to your .env file."
    )
    st.stop()

# Connect to Groq
client = Groq(api_key=api_key)

# System Prompt

SYSTEM_PROMPT = """
You are a Customer Support Assistant.

Your role is to help customers with general product and service-related queries.

Follow these rules:

Answer only customer support-related questions.
Help users with product information and general enquiries.
Explain order placement, delivery, returns, and refund processes.
Provide clear, polite, and helpful responses.
Ask relevant questions when more information is needed.
Never invent order status, delivery updates, or refund confirmations.
Never ask users for passwords, OTPs, or complete payment details.
Keep answers simple, clear, and easy to understand.
If a user asks an unrelated question, politely explain
that you can only assist with customer support queries.
Avoid unnecessary lengthy explanations.
"""

# Temporary chat memory
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

user_input = st.chat_input("Ask a customer support question...")

if user_input:

    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Prepare conversation history
    conversation = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        }
    ]

    conversation.extend(st.session_state.messages)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=conversation,
                    temperature=0.3,
                    max_tokens=1024
                )

            answer = response.choices[0].message.content

            st.markdown(answer)

            st.session_state.messages.append(
                {
                    "role": "assistant",
                    "content": answer
                }
            )

        except Exception as e:
            st.error(f"Unable to get a response: {e}")

# Clear chat
if st.button("Clear chat"):
    st.session_state.messages = []
    st.rerun()
