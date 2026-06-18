<div align="center">

# 🎙️ EchoMind

### Speak a question. Get an answer. Instantly.

A **voice-first AI chatbot** — talk into your microphone and get an intelligent reply, all without leaving the page. Your speech is transcribed with **AssemblyAI** and answered by **OpenAI**, served through a **FastAPI** backend and a clean **Streamlit** chat interface.

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=for-the-badge&logo=langchain&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-412991?style=for-the-badge&logo=openai&logoColor=white)
![AssemblyAI](https://img.shields.io/badge/AssemblyAI-2545FF?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-3DA639?style=for-the-badge)

</div>

---

## ✨ Overview

**EchoMind** lets you have a hands-free conversation with an AI. Click the mic, ask your question out loud, and the answer appears in a chat thread. Ask again — no page reload, the conversation just keeps going.

The project cleanly separates concerns:

- 🖥️ **Streamlit** captures audio from your browser mic and renders the chat.
- ⚡ **FastAPI** exposes a single `/ask` endpoint that orchestrates the pipeline.
- 🗣️ **AssemblyAI** converts speech to text.
- 🧠 **OpenAI** (via LangChain) generates the answer.

---

## 🚀 Features

- 🎤 **One-click voice input** — built-in browser microphone, no extra plugins.
- 💬 **Continuous chat** — ask follow-up questions without reloading the app.
- 🧩 **Clean front/back split** — Streamlit UI ↔ FastAPI service over a simple JSON API.
- 🔌 **Modular pipeline** — transcription and answering live in one reusable module (`transcribe.py`).
- 🔐 **Secrets via `.env`** — no API keys hardcoded in source.
- 🛠️ **Bonus utilities** — standalone scripts for CLI recording and audio processing.

---

## 🧠 How It Works

```mermaid
sequenceDiagram
    actor User
    participant UI as 🖥️ Streamlit (app.py)
    participant API as ⚡ FastAPI (backend.py)
    participant AAI as 🗣️ AssemblyAI
    participant LLM as 🧠 OpenAI

    User->>UI: 🎙️ Click mic & speak
    UI->>API: POST /ask  (audio.wav)
    API->>AAI: Upload audio + request transcript
    AAI-->>API: Transcribed text
    API->>LLM: Send the question
    LLM-->>API: Generated answer
    API-->>UI: { question, answer }
    UI-->>User: 💬 Renders Q&A in the chat
```

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|------------|
| **Frontend** | Streamlit (`st.audio_input` mic widget + chat UI) |
| **Backend** | FastAPI + Uvicorn |
| **Speech-to-Text** | AssemblyAI REST API |
| **Language Model** | OpenAI via LangChain (`langchain-openai`) |
| **CLI Recorder** | PyAudio + `wave` |
| **Audio Processing** | pydub (+ FFmpeg) |
| **Configuration** | python-dotenv |

---

## 📦 Project Structure

```
audio_processing/
├── app.py               # Streamlit frontend — mic widget + chat history
├── backend.py           # FastAPI backend — POST /ask endpoint
├── transcribe.py        # Core pipeline: AssemblyAI transcription + OpenAI answer
├── main.py              # Standalone CLI recorder (PyAudio → output.wav)
├── manipulate_audio.py  # Demo: boost volume & export to MP3 with pydub
├── my_key.py            # Your AssemblyAI API key   (gitignored)
├── .env                 # Your OpenAI API key       (gitignored)
├── requirements.txt     # Python dependencies
└── README.md
```

---

## ⚙️ Getting Started

### 1. Prerequisites

- **Python 3.10+**
- An **OpenAI API key** → https://platform.openai.com/api-keys
- An **AssemblyAI API key** → https://www.assemblyai.com/
- System libraries (only needed for the standalone audio scripts):

  ```bash
  # Debian / Ubuntu
  sudo apt install portaudio19-dev ffmpeg
  ```

### 2. Clone & install

```bash
git clone https://github.com/<your-username>/echomind.git
cd echomind

python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install streamlit fastapi "uvicorn[standard]" python-multipart \
            langchain-openai python-dotenv requests pyaudio pydub
```

### 3. Configure your API keys

Create a **`.env`** file in the project root:

```env
OPENAI_API_KEY="your-openai-key"
```

Create a **`my_key.py`** file in the project root:

```python
ASSEMBLY_AI_API_KEY = "your-assemblyai-key"
```

> 🔒 Both files are listed in `.gitignore` — your keys never get committed.

---

## ▶️ Running the App

Open **two terminals** (with the virtual environment activated in both):

```bash
# Terminal 1 — start the backend
uvicorn backend:app --reload
```

```bash
# Terminal 2 — start the frontend
streamlit run app.py
```

Now open the Streamlit URL (usually **http://localhost:8501**), click the 🎙️ microphone, ask your question, and watch the answer appear. Click the mic again to keep the conversation going.

---

## 🧩 Standalone Scripts

These run independently of the web app and are handy for testing or experimenting:

| Command | What it does |
|---------|--------------|
| `python main.py` | Records 5 seconds from your default mic into `output.wav`. Silences noisy ALSA/JACK logs on Linux. |
| `python transcribe.py` | Transcribes `output.wav` and writes the Q&A to `decoded_text.txt`. |
| `python manipulate_audio.py` | Boosts `output.wav` by +10 dB and exports it to `mashup.mp3` (requires FFmpeg). |

---

## 🔐 Configuration & Security

- **Never commit secrets.** `.env` and `my_key.py` are gitignored by default.
- **Rotate leaked keys.** If a key was ever committed or shared, revoke it and generate a new one.
- Consider consolidating both keys into a single `.env` file for consistency.

---

## 🗺️ Roadmap

- [ ] Conversation memory across questions (context-aware replies)
- [ ] Text-to-speech so the bot *talks back*
- [ ] Streaming / real-time transcription
- [ ] Dockerfile + `docker-compose` for one-command setup
- [ ] Cloud deployment guide

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to open an issue or submit a pull request.

---

## 📄 License

Released under the **MIT License**.

<div align="center">

Built with ❤️ using FastAPI, Streamlit, AssemblyAI & OpenAI.

</div>
