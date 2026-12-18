import os
import streamlit as st

st.set_page_config(page_title="Portfolio Demo App", page_icon="🚀")
st.title("Portfolio Demo App")
st.write("GitHub + LinkedIn showcase kosam ready ayina starter app.")

api_key_present = bool(os.getenv("GEMINI_API_KEY") or os.getenv("OPENAI_API_KEY"))
st.caption("API key status: Configured" if api_key_present else "API key status: Demo mode (no key set)")

user_input = st.text_area("Input / Prompt", placeholder="Sample input ivvu...")
if st.button("Run Demo"):
    if not user_input.strip():
        st.warning("Mundhu konchem text ivvu.")
    else:
        st.success("Output ready!")
        st.code(f"Processed input: {user_input.strip()}", language="text")
