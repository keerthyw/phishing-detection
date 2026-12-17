import streamlit as st
from checker import check

st.title("🎣 Phishing Website Detector")

url = st.text_input("Paste a URL to check")
if st.button("Check") and url:
    is_phish, prob, reason, feats = check(url)
    if is_phish:
        st.error(f"⚠️ Likely PHISHING ({prob:.0%} sure)")
    else:
        st.success("✅ Looks legitimate")
    st.caption(f"Decided by: {reason}")
    st.subheader("What the model looked at")
    st.json(feats)