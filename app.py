import streamlit as st
import pandas as pd
from database_loader import load_or_build_database
from retrieval import retrieve
from generation import generate_answer
from pricing import calculate_cost

st.title("🍗 Nutrition Chatbot")
st.caption("Ask me about calories, protein, fat, and carbs (English works best for now)")

@st.cache_resource
def load_database():
    df_clean = pd.read_csv("data/nutrition_clean.csv")
    return load_or_build_database(df_clean)

database = load_database()

if "messages" not in st.session_state:
    st.session_state.messages = []
if "total_cost_thb" not in st.session_state:
    st.session_state.total_cost_thb = 0.0

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("Ask about nutrition..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            results = retrieve(question, database, k=3)
            answer, usage = generate_answer(question, results)
            cost = calculate_cost(usage)
            st.session_state.total_cost_thb += cost["cost_thb"]

            st.markdown(answer)
            st.caption(f"tokens: {cost['total_tokens']} · cost: {cost['cost_thb']:.4f} บาท")

    st.session_state.messages.append({"role": "assistant", "content": answer})

with st.sidebar:
    st.metric("Total session cost", f"{st.session_state.total_cost_thb:.4f} บาท")