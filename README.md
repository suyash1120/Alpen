# Alpen 🏔️

**An AI-powered conversational assistant built with Python, Google Gemini, and NiceGUI.**

Alpen is a web-based AI chatbot designed to provide real-time conversational experiences using Google's Gemini API. It features asynchronous response streaming, multi-turn conversation memory, and a clean, modern interface inspired by mountain landscapes.

> 🚧 **Status:** In Development

## ✨ Features

- **AI-powered conversations:** Generate responses using Google's Gemini API.
- **Real-time streaming:** Display AI responses progressively as they are generated.
- **Contextual memory:** Maintain conversation context across multiple messages.
- **Conversation management:** Start a new conversation and reset chat history.
- **Markdown rendering:** Display formatted text, lists, and code blocks.
- **Modern UI:** Minimal, responsive interface with a mountain-inspired visual design.
- **Secure configuration:** Store API credentials in environment variables.
- **Error handling:** Handle unsuccessful API requests without crashing the application.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini API | Large language model |
| Google Gen AI SDK | Gemini API integration |
| NiceGUI | Web interface |
| python-dotenv | Environment variable management |
| Pydantic | Data validation |
| Git & GitHub | Version control |

## 📁 Project Structure

```text
Alpen/
│
├── app.py                # NiceGUI frontend and UI logic
├── gemini_client.py      # Gemini integration and chat management
├── config.py             # Environment configuration
│
├── .env                  # API credentials (not committed)
├── .env.example          # Example environment configuration
├── .gitignore            # Git exclusions
├── requirements.txt      # Project dependencies
└── README.md             # Project documentation
```




## 🧠 How It Works

Alpen separates its user interface from its AI integration.

**Frontend — `app.py`**
- Handles the NiceGUI interface.
- Displays user and AI messages.
- Manages user interactions and chat resets.
- Updates the interface as responses stream in.

**Backend — `gemini_client.py`**
- Connects to Google's Gemini API.
- Maintains conversation history.
- Handles asynchronous response streaming.
- Applies system instructions and conversation limits.

**Configuration — `config.py`**
- Loads API credentials from environment variables.
- Keeps sensitive configuration outside the source code.

## 🗺️ Development Roadmap

- [x] Python environment and Gemini API setup
- [x] Single-turn AI interaction
- [x] Multi-turn conversation support
- [x] Conversation history management
- [x] System instructions
- [x] Streaming AI responses
- [x] NiceGUI frontend
- [x] Gemini and NiceGUI integration
- [ ] Improved error handling and retry mechanisms
- [ ] Per-user conversation isolation
- [ ] Persistent conversation storage
- [ ] UI and accessibility improvements
- [ ] Deployment

## 🔐 Security

- API credentials are stored in `.env`.
- `.env` is excluded through `.gitignore`.
- Never expose API keys in source code or public repositories.
- Production deployment will require appropriate session isolation and secret management.

## 🎯 Project Objective

Alpen is a hands-on project focused on learning how to build AI-powered applications, integrate LLM APIs, manage conversational context, implement asynchronous streaming, and develop interactive Python web interfaces.

## 📄 License

License to be determined.

---

**Built with Python, Gemini, and curiosity.** 🏔️