# Alpen 🏔️

**An AI-powered conversational assistant built with Python, Google Gemini, NiceGUI, and Supabase.**

Alpen is a web-based AI chat application featuring real-time streaming responses, multi-turn conversation memory, Supabase user authentication, and a clean mountain-inspired interface.

> 🚧 **Status:** In Development

## ✨ Features

- **AI-powered conversations:** Real-time streaming responses using Google's Gemini API (`google-genai` SDK).
- **Tuned for accuracy:** Low-temperature generation (`temperature=0.2`, `top_p=0.85`) and strict system instructions to minimize hallucinations and avoid guessing.
- **Contextual memory:** Retains up to 15 conversation turns (`MAX_HISTORY_TURNS = 15`) per session.
- **User authentication:** Sign up, log in, session restore, and log out powered by Supabase Auth.
- **Markdown rendering:** Cleanly displays formatted text, lists, and syntax-highlighted code blocks.
- **Conversation management:** Start a new chat and reset history anytime without reloading.
- **Secure configuration:** Loads API keys and secrets from `.env`.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API (`google-genai`) | Large language model & async streaming |
| NiceGUI | Web interface & state management |
| Supabase | Authentication & database persistence |
| python-dotenv | Environment variable management |
| Pydantic | Data validation |

## 📁 Project Structure

```text
Chatlit/
├── app.py                  # NiceGUI entry point and routing
├── auth.py                 # Supabase session restore and sign-out helpers
├── config.py               # Environment variable loading and validation
├── supabase_client.py      # Supabase client factory
├── ai/
│   ├── conversation.py     # GeminiChat class and multi-turn history
│   ├── llm.py              # Gemini API streaming client and model config
│   └── prompts.py          # System instructions and assistant identity
├── database/
│   ├── conversations.py    # Conversation CRUD helpers
│   └── messages.py         # Message persistence helpers
├── ui/
│   ├── auth_controller.py  # Login and signup handlers
│   ├── auth_ui.py          # Authentication screen
│   ├── chat_ui.py          # Main chat interface
│   └── theme.py            # Shared CSS and styling
├── .env.example            # Example environment configuration
├── requirements.txt        # Project dependencies
└── README.md               # Project documentation
```

## 🚀 Getting Started

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure environment variables:**
   Copy `.env.example` to `.env` and fill in your credentials:
   ```env
   GEMINI_API_KEY=your_gemini_api_key_here
   SUPABASE_URL=your_supabase_project_url
   SUPABASE_PUBLISHABLE_KEY=your_supabase_publishable_key
   ALPEN_STORAGE_SECRET=replace_with_a_random_secret
   # Optional: override the default model (defaults to gemini-3.5-flash-lite)
   # GEMINI_MODEL=gemini-3.5-flash-lite
   ```

3. **Run the app:**
   ```bash
   python app.py
   ```
   Then open `http://localhost:8080` in your browser.

## 🔐 Security

- Store all API keys and secrets in `.env` (excluded from Git via `.gitignore`).
- Never commit `.env` or expose credentials in source code.

---

**Built with Python, Gemini, and curiosity.** 🏔️
