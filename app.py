import streamlit as st
import groq
import pandas as pd
import plotly.express as px
import webbrowser
import pathlib
import threading
import time
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# ==========================================
# 🚀 AUTO-OPEN LANDING PAGE LOGIC
# ==========================================
def open_landing_page():
    time.sleep(3)  # Wait 3 seconds for Streamlit to fully boot up
    index_path = pathlib.Path(__file__).parent / "index.html"
    if index_path.exists():
        webbrowser.open(f"file://{index_path.resolve()}")
        print(f"✅ Automatically opened {index_path.name} in your browser!")

threading.Thread(target=open_landing_page, daemon=True).start()
# ==========================================

# 1. PAGE CONFIG
st.set_page_config(page_title="Mantle Agent Copilot", page_icon="🤖", layout="wide")

# 2. SIDEBAR (Agent Identity & Settings)
st.sidebar.title("🤖 Agent Identity (ERC-8004)")
st.sidebar.markdown("""
**Agent Name:** AlphaHound-01  
**Wallet:** `0x742d...4f2E`  
**Decisions Logged:** 1,402  
**Success Rate:** 87.4%
""")

st.sidebar.divider()

# Pre-fill the API key from .env, but allow manual override in the UI
env_api_key = os.getenv("GROQ_API_KEY", "")
api_key = st.sidebar.text_input("Groq API Key", value=env_api_key, type="password")


# 3. MAIN AREA - TABS
tab1, tab2 = st.tabs(["💬 Chat with Agent", "📊 Performance Analytics"])

# TAB 1: Chat with Agent
with tab1:
    st.header("Mantle DeFi AI Agent")
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {"role": "assistant", "content": "Hello! I am AlphaHound-01, your Mantle Network DeFi expert. Ask me about smart money, yield strategies, or market anomalies!"}
        ]

    # Display chat history
    for msg in st.session_state.messages:
        st.chat_message(msg["role"]).write(msg["content"])

    # Chat input logic
    if prompt := st.chat_input("Ask about Mantle DeFi, smart money, or trading strategies..."):
        if not api_key:
            st.error("Please enter your Groq API Key in the sidebar to start chatting.")
        else:
            st.session_state.messages.append({"role": "user", "content": prompt})
            st.chat_message("user").write(prompt)

            try:
                # Call Groq API
                client = groq.Groq(api_key=api_key)

                system_prompt = (
                    "You are an expert on-chain AI trading agent operating on the Mantle Network. "
                    "You analyze DeFi protocols (like Merchant Moe, mETH), track smart money, "
                    "and provide concise, highly actionable trading insights. "
                    "Always format your responses with bullet points and bold text for readability."
                )

                chat_messages = [
                    {"role": "system", "content": system_prompt},
                    *[{"role": m["role"], "content": str(m["content"])} for m in st.session_state.messages],
                ]

                completion = client.chat.completions.create(
                    model="llama-3.1-8b-instant",
                    messages=chat_messages,
                    stream=False,
                )

                assistant_text = completion.choices[0].message.content or ""

                st.chat_message("assistant").write(assistant_text)
                st.session_state.messages.append({"role": "assistant", "content": assistant_text})

                
            except Exception as e:
                st.error(f"Error connecting to Groq: {e}. Check your API key or try again later.")

# TAB 2: Performance Analytics
with tab2:
    st.header("Agent Performance Analytics")
    
    # Generate mock data
    days = range(1, 31)
    roi: list[float] = [0.0]
    for i in range(1, 30):
        roi.append(roi[-1] + (2.5 if i % 3 != 0 else -1.2)) 

    df = pd.DataFrame({
        "Day": days,
        "Cumulative_ROI_%": roi,
        "Gas_Spent_MNT": [round(10 + i*0.5, 2) for i in range(30)],
        "Decisions_Made": [15 + (i % 5) for i in range(30)]
    })
    
    fig = px.line(df, x="Day", y="Cumulative_ROI_%", title="Agent ROI vs Time", markers=True)
    st.plotly_chart(fig, use_container_width=True)
    st.dataframe(df, use_container_width=True, hide_index=True)