import streamlit as st
import google.generativeai as genai
import os
from PyPDF2 import PdfReader

# --- CONFIGURATION & THEME ---
st.set_page_config(page_title="Unified Asset & Operations Brain", layout="wide")
st.title("🏗️ Unified Asset & Operations Brain")
st.subheader("ET AI Hackathon 2.0 - Phase 2 Prototype")

# --- SIDEBAR: Multimodal Document Vault ---
with st.sidebar:
    st.header("📂 Multimodal Vault")
    api_key = st.text_input("Enter Google AI API Key:", type="password")
    uploaded_files = st.file_uploader(
        "Ingest PDFs, Manuals, or Logs", 
        type=['pdf', 'txt', 'csv'], 
        accept_multiple_files=True
    )
    
    if api_key:
        genai.configure(api_key=api_key)
    
    st.info("Status: P0 - MVP Core Functionality")

# --- SYSTEM INSTRUCTIONS (From PDF Section 3.2) ---
SYSTEM_INSTRUCTION = """
You are the Unified Asset & Operations Brain for heavy industrial facilities.
OPERATIONAL MANDATES:
1. Grounding: Answer queries STRICTLY using the document context provided.
2. Citation: For every instruction, technical specification, or troubleshooting step, append an explicit citation in the format: [Document Name | Section | Page Number].
3. Fallback: If a user query cannot be verified against the loaded context, respond ONLY with: 'Information not found in current operational records.'
4. Safety First: Always highlight mandatory PPE, lock-out/tag-out (LOTO) protocols, and pressure relief checks prior to providing repair steps.
"""

# --- CORE LOGIC: Context Processing ---
def process_documents(files):
    combined_text = ""
    for file in files:
        if file.type == "application/pdf":
            reader = PdfReader(file)
            for i, page in enumerate(reader.pages):
                combined_text += f"\n[Doc: {file.name} | Page: {i+1}]\n" + page.extract_text()
        else:
            combined_text += f"\n[Doc: {file.name}]\n" + file.read().decode("utf-8")
    return combined_text

# --- UI TABS ---
tab1, tab2, tab3 = st.tabs(["💬 Expert Copilot", "🔍 Autonomous RCA", "🛡️ Compliance Audit"])

# --- TAB 1: EXPERT KNOWLEDGE COPILOT ---
with tab1:
    st.write("### Knowledge Retrieval & Field Support")
    if not api_key:
        st.warning("Please enter an API Key in the sidebar to begin.")
    else:
        if "messages" not in st.session_state:
            st.session_state.messages = []

        # Display chat history
        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])

        if prompt := st.chat_input("Ask about torque specs, wiring, or LOTO..."):
            st.session_state.messages.append({"role": "user", "content": prompt})
            with st.chat_message("user"):
                st.markdown(prompt)

            # Process Context
            context = process_documents(uploaded_files) if uploaded_files else "No documents uploaded."
            
            # Initialize Gemini 1.5 Flash (as per TRD Section 3.1)
            model = genai.GenerativeModel(
                model_name="gemini-1.5-flash",
                system_instruction=SYSTEM_INSTRUCTION
            )

            with st.chat_message("assistant"):
                full_prompt = f"CONTEXT:\n{context}\n\nUSER QUERY: {prompt}"
                response = model.generate_content(full_prompt)
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "content": response.text})

# --- TAB 2: AUTONOMOUS RCA ENGINE ---
with tab2:
    st.write("### Root Cause Analysis (RCA) Workflow")
    symptom = st.text_area("Input Current Symptom:", placeholder="e.g., Vibration exceeds 8.5 mm/s on Bearing B-2...")
    
    if st.button("Generate RCA Report"):
        if uploaded_files and api_key:
            model = genai.GenerativeModel("gemini-1.5-pro") # Using Pro for complex RCA
            context = process_documents(uploaded_files)
            rca_prompt = f"Based on these logs: {context}, perform an RCA for this symptom: {symptom}. Provide Probable Cause, Immediate Action, and Preventive Standard."
            
            with st.spinner("Correlating historical logs and OEM troubleshooting trees..."):
                response = model.generate_content(rca_prompt)
                st.success("RCA Analysis Complete")
                st.markdown(response.text)
        else:
            st.error("Please upload historical logs (CSV/PDF) in the Vault first.")

# --- TAB 3: COMPLIANCE & AUDIT ---
with tab3:
    st.write("### Factory Act & OISD Compliance Check")
    permit_text = st.text_area("Paste Active Work Permit (PTW) Details:")
    if st.button("Run Compliance Audit"):
        st.info("P1 Feature: Cross-referencing against Factory Act guidelines...")
        # Simulated logic for the Audit Agent
        st.warning("Non-Conformance Detected: Hot Work permit issued near Gas Zone 1 requires additional fire watch citation [OISD-STD-105].")