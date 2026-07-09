# Mudrika 🤟

### Real-Time Speech-to-Sign Language Translation with Emotion-Aware 3D Avatar

Mudrika is an AI-powered accessibility application that translates spoken or uploaded audio/video into sign language animations performed by a 3D avatar. The system combines offline speech recognition, NLP-based grammar conversion, emotion detection, and avatar animation to provide more natural and expressive communication for people with hearing impairments.

> Developed by B.Tech CSE students at Banasthali Vidyapith with the goal of improving communication between the hearing-impaired community and the general population.

---

## 🛠️ Tech Stack

### Frontend
- React
- React Three Fiber
- Three.js

### Backend
- Flask
- Flask-CORS
- Python

### AI / NLP
- Vosk
- DistilBERT
- Librosa

### Database
- SQLite

### Tools
- Blender

---

## ✨ Features

- **Speech recognition** — offline transcription of audio using [Vosk](https://alphacephei.com/vosk/).
- **NLP → ASL grammar conversion** — reorders English sentences into simplified ASL-style topic-comment structure and strips filler/auxiliary words.
- **Fingerspelling fallback** — words with no known sign are automatically spelled out letter by letter.
- **Emotion detection (text + audio fusion)** — combines a rule-based/DistilBERT text-emotion classifier with an audio-emotion model, and fuses the two into a single confidence-weighted result.
- **3D avatar rendering** — a React Three Fiber / Three.js avatar plays back the corresponding sign animations, synced to a queue of tokens.
- **Two input modes** — live microphone recording or uploading an audio/video file.
- **Sign lookup database** — a SQLite table mapping words/letters to animation clips, easily extendable with new signs.

---

## 🎯 Problem Statement

Communication between people who rely on sign language and those who do not often requires a human interpreter. Mudrika aims to bridge this gap by automatically translating spoken language into sign language while preserving the speaker's emotional expression through an animated avatar.

---

## 🏗️ Architecture

```
Mic / Uploaded Audio
        │
        ▼
 Audio Converter (utils/audio_converter.py)  → 16kHz WAV
        │
        ▼
 ASR — Vosk (asr/vosk_asr.py)                → raw transcript
        │
        ▼
 NLP Pipeline (nlp/pipeline.py)
   ├─ NLPProcessor → ASL token reordering, stop-word removal, fingerspelling
   └─ DistilBERT text-emotion classifier
        │
        ▼
 Audio Emotion Detector (emotion/audio_emotion.py)
        │
        ▼
 Emotion Fusion (backend/app.py: fuse_emotions)
        │
        ▼
 Sign Lookup (db/dao.py → database/sign.db)  → animation names
        │
        ▼
 Structured Translation Output { text, tokens, actions, emotion }
        │
        ▼
 React Frontend → Avatar3D.jsx (Three.js) plays animation queue
```

**Backend:** Flask, Flask-CORS, Vosk, Librosa, NumPy, SoundFile
**Frontend:** React 19, `@react-three/fiber`, `@react-three/drei`, Three.js
**Database:** SQLite (`database/sign.db`)

---

## 📁 Project Structure

```
Mudrika/
├── backend/
├── nlp/
├── database/
├── frontend/
├── docs/
└── screenshots/
```
---

## 🚀 Getting Started

### Prerequisites

- Python 3.10+ (the included Vosk model was tested against 3.10/3.13)
- Node.js + npm
- A working microphone (for live recording mode)

### 1. Backend setup

```bash
cd backend
python -m venv venv
source venv/bin/activate      # on Windows: venv\Scripts\activate
pip install -r requirements.txt
```

Set up the sign database (run once from the project root):

```bash
python database/db_setup.py
python database/insert_signs.py
```

Run the Flask server:

```bash
cd backend
python app.py
```

### 2. Frontend setup

```bash
cd frontend
npm install
npm start
```

Ensure that both the frontend and backend are running before using the application.
---

## 🚀 Future Scope

- Expand the sign language vocabulary.
- Support Indian regional languages.
- Improve continuous sentence-level signing.
- Deploy on mobile platforms.
- Integrate real-time webcam support.

---

## 🧩 Adding New Signs

New signs can be added by updating the SQLite sign database and corresponding avatar animations.

---

## 👥 Team

Developed by:

- Avni Mahawar
- Sanya Anand
- Simran Govil
- Srishti Sharma

B.Tech Computer Science & Engineering  
Banasthali Vidyapith

---

## 📄 License

This repository is shared for educational and portfolio purposes.

All rights to the source code and project assets remain with the authors unless otherwise stated. Please contact the authors before reusing or redistributing substantial portions of this project.

---

## 📚 Research Status

Mudrika is an ongoing academic project. This repository showcases the public implementation and system architecture for educational and portfolio purposes. Certain research assets and experimental resources have been omitted while publication and intellectual property activities are under consideration.