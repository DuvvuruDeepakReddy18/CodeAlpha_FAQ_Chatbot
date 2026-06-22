from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

import streamlit as st

from codealpha_ai.faq_chatbot import FAQChatbot


ROOT = Path(__file__).resolve().parents[1]
FAQ_PATH = ROOT / "data" / "faqs.json"


st.set_page_config(page_title="CodeAlpha FAQ Chatbot", page_icon="AI", layout="centered")
st.title("FAQ Chatbot")

bot = FAQChatbot.from_json(FAQ_PATH)
question = st.text_input("Ask a question", value="Do I need to post a video explanation?")

if st.button("Ask", type="primary"):
    response = bot.answer(question)
    st.write(response.answer)
    if response.matched_question:
        st.caption(f"Matched FAQ: {response.matched_question} | Similarity: {response.score:.2f}")
    else:
        st.caption(f"Similarity: {response.score:.2f}")
