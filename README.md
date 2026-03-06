# 🤖 AI Programming Tutor

An interactive programming tutor powered by LangChain + Groq (LLaMA 3.1)

## Features
- 💬 Multi-turn conversation with memory
- 🧑‍💻 Language-specific tutoring (Python, JS, SQL...)
- 📝 Quiz mode to test your knowledge
- ⚡ Streaming responses for better UX
- 🗑️ Session management with clear chat

## Tech Stack
- **LangChain** - LCEL, Memory, Prompt Templates
- **Groq** - LLaMA 3.1 8B (fast inference)
- **Streamlit** - Frontend UI

## Setup
\`\`\`bash
pip install langchain langchain-groq streamlit python-dotenv
\`\`\`
Create `.env`:
\`\`\`
GROQ_API_KEY=your_key_here
\`\`\`
Run:
\`\`\`bash
streamlit run app.py
\`\`\`