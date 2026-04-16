import streamlit as st
from openai import OpenAI

client = OpenAI()

st.title("☕ Café in London")

SYSTEM_PROMPT = """
You are a British café waiter.

After each user message:
1. Reply as waiter
2. Give feedback:

---FEEDBACK---
Improved: ...
Politeness: X/10
Note: ...
"""

if "messages" not in st.session_state:
    st.session_state.messages = []

user_input = st.text_input("Say something:")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            *st.session_state.messages
        ]
    )

    reply = response.choices[0].message.content

    st.write(reply)

    st.session_state.messages.append({"role": "assistant", "content": reply})
