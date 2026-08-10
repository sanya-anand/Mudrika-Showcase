# Mudrika 🤟

### Real-Time Speech-to-Sign Language Translation with Emotion-Aware 3D Avatar

Mudrika is an AI-powered accessibility application that translates spoken or uploaded audio/video into sign language animations performed by a 3D avatar. The system combines offline speech recognition, NLP-based grammar conversion, emotion detection, and avatar animation to provide more natural and expressive communication for people with hearing impairments.

> Developed by a team of B.Tech Computer Science & Engineering students at Banasthali Vidyapith to improve communication accessibility through AI-powered sign language translation.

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

## 🖥️ Application Preview

### Home Page

<p align="center">
  <img src="screenshots/home.png" width="90%">
</p>

### About Us

<p align="center">
  <img src="screenshots/about.png" width="90%">
</p>

### System Interface

<p align="center">
  <img src="screenshots/system.png" width="90%">
</p>

### Input Modes

<p align="center">
  <img src="screenshots/input_modes.png" width="90%">
</p>

### Microphone Input

<p align="center">
  <img src="screenshots/mic_input.png" width="90%">
</p>

### Audio / Video Input

<p align="center">
  <img src="screenshots/system_input.png" width="90%">
</p>

### 3D Avatar Output

<p align="center">
  <img src="screenshots/avatar_output.png" width="90%">
</p>

### Contact Us

<p align="center">
  <img src="screenshots/contact.png" width="90%">
</p>

---

## 🧠 System Architecture

### Complete System Architecture

<p align="center">
  <img src="screenshots/architecture.jpeg" width="90%">
</p>

### NLP Pipeline

<p align="center">
  <img src="screenshots/nlp_pipeline.jpeg" width="90%">
</p>

### Emotion Detection & Fusion

<p align="center">
  <img src="screenshots/emotion_module.jpeg" width="90%">
</p>

### Sign Language Generation & Avatar Pipeline

<p align="center">
  <img src="screenshots/avatar_pipeline.jpeg" width="90%">
</p>

---

## 🎭 Emotion-Aware Avatar

Mudrika adapts the avatar's facial expression according to the detected emotion.

<p align="center">
  <img src="screenshots/happy.jpeg" width="23%">
  <img src="screenshots/sad.jpeg" width="23%">
  <img src="screenshots/angry.jpeg" width="23%">
  <img src="screenshots/excited.jpeg" width="23%">
</p>

<p align="center">
  <b>Happy</b>&nbsp;&nbsp;&nbsp;&nbsp;
  <b>Sad</b>&nbsp;&nbsp;&nbsp;&nbsp;
  <b>Angry</b>&nbsp;&nbsp;&nbsp;&nbsp;
  <b>Excited</b>
</p>

---

## 😊 Facial Animation

Mudrika uses facial morph targets / shape keys to control individual facial components.

<p align="center">
  <img src="screenshots/brow_inner_up.jpeg" width="23%">
  <img src="screenshots/brow_left_down.jpeg" width="23%">
  <img src="screenshots/brow_right_down.jpeg" width="23%">
  <img src="screenshots/eyes_wide.jpeg" width="23%">
</p>

<p align="center">
  <img src="screenshots/mouth_frown.jpeg" width="23%">
  <img src="screenshots/mouth_open.jpeg" width="23%">
  <img src="screenshots/mouth_smile.jpeg" width="23%">
</p>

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
 Translation Output {Text + Sign Tokens + Emotion}
        │
        ▼
 React Frontend → Avatar3D.jsx (Three.js) plays animation queue
```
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

## 💡 Key Contributions

- Designed and implemented an end-to-end speech-to-sign language translation pipeline.
- Developed a rule-based NLP module for sign-language-friendly sentence transformation.
- Integrated offline speech recognition using Vosk.
- Combined text- and audio-based emotion detection for expressive avatar rendering.
- Built a React + Three.js interface to animate a 3D avatar based on generated sign sequences.

---

## ⚙️ Engineering Challenges

- Translating spoken English into sign-language-friendly sentence structures.
- Synchronizing avatar animations with generated sign tokens.
- Combining text and audio emotion predictions into a unified output.
- Handling unknown vocabulary through fingerspelling.
- Designing an extensible sign lookup database for scalable vocabulary expansion.

---

## 🚀 Future Scope

- Expand the sign language vocabulary.
- Support Indian regional languages.
- Improve continuous sentence-level signing.
- Deploy on mobile platforms.
- Integrate real-time webcam support.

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

## 📚 Research Status

Mudrika is an ongoing academic project. This repository presents a public showcase of the system architecture and implementation. Certain research assets and experimental components have been intentionally omitted while publication and intellectual property activities are under consideration.
