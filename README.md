# 🤖 Mantle Agent Copilot (AlphaHound-01)

**Track:** AI Alpha & Data / AI DevTools  
**Hackathon:** The Turing Test Hackathon 2026 (Mantle Network)


## 🚀 Project Overview
Mantle Agent Copilot is an ultra-low latency AI agent designed to analyze Mantle Network DeFi ecosystems, track smart money, and provide actionable trading insights. Built for the "AI Awakening" phase, it demonstrates how autonomous agents can interact with on-chain data in real-time.

## ✨ Key Features
- **Sub-Second Inference:** Powered by **Groq** (Llama-3 8B Instant) to ensure time-to-first-token is under 200ms, making it viable for high-frequency on-chain decision execution.
- **ERC-8004 Agent Identity:** The agent operates under a verifiable on-chain identity (ERC-8004 standard), tracking its decision history, success rate, and gas efficiency permanently.
- **Mantle DeFi Expert:** Fine-tuned system prompts specifically for Mantle protocols (Merchant Moe, mETH, Agni Finance).
- **Performance Analytics:** Real-time dashboard tracking the agent's cumulative ROI, gas spent in MNT, and total on-chain decisions made.

## 🛠️ Tech Stack
- **Frontend/UI:** Streamlit (Python)
- **AI Inference:** Groq API
- **Data & Analytics:** Pandas, Plotly
- **Target Network:** Mantle Network

## 🏃‍♂️ How to Run Locally
1. Clone the repository:
   ```bash
   git clone <your-repo-url>
   cd mantle-agent-copilot
   ```

2. Install dependencies:
  ```bash
  pip install -r requirements.txt
  ```

3. Run the Streamlit app:
  ```
  python -m streamlit run app.py
  ```

4. Enter your free Groq API key in the sidebar and start chatting!



