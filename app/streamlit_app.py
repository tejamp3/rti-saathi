import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(page_title="RTI Saathi", page_icon="⚖️", layout="centered")

st.title("⚖️ RTI Saathi")
st.subheader("Your AI-powered RTI Assistant")

tab1, tab2 = st.tabs(["📝 Draft RTI", "📖 Explain Response"])

with tab1:
    st.markdown("### Describe your problem")
    problem = st.text_area("What issue are you facing?", height=150,
        placeholder="E.g. My local municipal corporation has not cleared garbage for 3 weeks...")
    state = st.selectbox("Select your state", [
        "Andhra Pradesh", "Telangana", "Maharashtra", "Karnataka",
        "Tamil Nadu", "Delhi", "Gujarat", "Rajasthan", "Uttar Pradesh",
        "West Bengal", "Kerala", "Madhya Pradesh", "Bihar", "Punjab"
    ])
    if st.button("Generate RTI Application", type="primary"):
        if problem.strip():
            with st.spinner("Drafting your RTI application..."):
                response = requests.post(f"{API_URL}/draft-rti",
                    json={"problem": problem, "state": state})
                if response.status_code == 200:
                    rti_draft = response.json()["rti_draft"]
                    st.success("RTI Application Generated!")
                    st.text_area("Your RTI Application", rti_draft, height=400)
                    st.download_button("📥 Download RTI", rti_draft,
                        file_name="rti_application.txt", mime="text/plain")
                else:
                    st.error("Something went wrong. Please try again.")
        else:
            st.warning("Please describe your problem first.")

with tab2:
    st.markdown("### Paste the RTI response you received")
    rti_response = st.text_area("RTI Response Text", height=200,
        placeholder="Paste the official response you received here...")
    if st.button("Explain in Simple English", type="primary"):
        if rti_response.strip():
            with st.spinner("Analyzing response..."):
                response = requests.post(f"{API_URL}/explain-response",
                    json={"rti_response": rti_response})
                if response.status_code == 200:
                    explanation = response.json()["explanation"]
                    st.success("Here's what it means:")
                    st.markdown(explanation)
                else:
                    st.error("Something went wrong. Please try again.")
        else:
            st.warning("Please paste an RTI response first.")