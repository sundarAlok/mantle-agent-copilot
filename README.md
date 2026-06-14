# 🤖 Mantle Agent Copilot (AlphaHound-01)

**Track:** AI Alpha & Data / AI DevTools  
**Hackathon:** The Turing Test Hackathon 2026 (Mantle Network)

## 🚀 Project Overview
Mantle Agent Copilot is an ultra-low latency AI agent designed to analyze Mantle Network DeFi ecosystems, track smart money, and provide actionable trading insights. Built for the "AI Awakening" phase, it features a sleek landing page that seamlessly launches an interactive dashboard, demonstrating how autonomous agents can interact with on-chain data in real-time.

## ✨ Key Features
- **Sub-Second Inference:** Powered by Groq (Llama-3 8B Instant) for under 200ms response times, enabling high-frequency decision execution.
- **ERC-8004 Agent Identity:** Simulated on-chain identity tracking decision history, success rates, and gas efficiency.
- **Dual-Interface UX:** A polished HTML landing page auto-opens on launch, linking directly to the live AI chat and analytics dashboard.
- **Secure Configuration:** Uses environment variables (.env) for secure API key management.
- **Performance Analytics:** Real-time dashboard tracking cumulative ROI, MNT gas costs, and on-chain decision metrics.

## 🛠️ Tech Stack
- **Frontend/UI:** Streamlit + Custom HTML/CSS
- **AI Inference:** Groq API
- **Data & Visualization:** Pandas, Plotly
- **Environment:** python-dotenv
- **Target Network:** Mantle Network

## 🏃‍♂️ How to Run Locally

1. Clone the repository:
   git clone <your-repo-url>
   cd mantle-agent-copilot

2. Install dependencies:
   python -m pip install -r requirements.txt

3. Set up your API Key:
   Create a file named .env in the root directory and add your key:
   GROQ_API_KEY=your_actual_groq_api_key_here

4. Launch the App:
   python -m streamlit run app.py

Note: The app will automatically open the index.html landing page in your browser after a few seconds. Click "Launch AI Agent" to access the live dashboard.


## 📜 Acknowledgments
Built for The Turing Test Hackathon 2026. Powered by Mantle Network, Groq, and Streamlit.