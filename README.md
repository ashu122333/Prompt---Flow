# 🎙️ Voice Prompt
 
> Talk to your LLMs instead of typing. A minimal Windows desktop app that turns your voice into polished, ready-to-paste prompts using Google Gemini.
 
<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3.11+-blue?logo=python&logoColor=white">
  <img alt="Platform" src="https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white">
  <img alt="Status" src="https://img.shields.io/badge/Status-MVP-orange">
</p>
---
 
# 📸 See It In Action
❌ The Old Way — Typing It Out
Typing detailed prompts is slow, error-prone, and frustrating. By the time you're done, you've made typos, jumbled the requirements, and wasted ~45 seconds.
<p align="center">
  <img src="assets/type.png" alt="Typing out a prompt with errors" width="700">
</p>

"can u write me a python function that take a list of dictionery and sort them by a key i pass also handle if key dosent exist in some dict and return a default and also add type hints please"
⏱️ ~45 seconds • Riddled with typos and run-on sentences


🎤 Voice Typing — Faster, But Raw
Built-in dictation (Windows Win+H or Chrome's mic) is faster, but transcription errors creep in and the output is still one ugly run-on sentence with no punctuation or structure.
<p align="center">
  <img src="assets/voice.png" alt="Built-in voice typing with errors" width="700">
</p>

"can you write me a python function that takes a list of dictionary and short them by a key i pass also handle if the key doesn't exist in some duct and return a default and also add tight hints please"
⏱️ ~15 seconds • Faster, but short→sort, duct→dict, tight hints→type hints


✅ Voice Prompt — Fast AND Polished
Speak naturally. Gemini fixes grammar, structures the request, and preserves technical terms. The clean prompt is auto-copied to your clipboard in ~3 seconds. Just paste and go.
<p align="center">
  <img src="assets/app.png" alt="Voice Prompt polished output" width="700">
</p>

"Can you write a Python function that takes a list of dictionaries and sorts them by a key I pass in? It should also handle the case where the key doesn't exist in some dictionaries and return a default value. Please add type hints."
⏱️ ~3 seconds • Polished, structured, technical terms preserved


# 🎬 App States
<table>
  <tr>
    <th width="50%">🔴 Recording</th>
    <th width="50%">❌ Cancelled</th>
  </tr>
  <tr>
    <td>
      <img src="assets/start.png" alt="App while recording — pulsing mic indicator follows cursor">
    </td>
    <td>
      <img src="assets/canceled.png" alt="App after pressing END to cancel — recording discarded">
    </td>
  </tr>
  <tr>
    <td>A pulsing mic icon follows your cursor while recording. Press <code>Ctrl+Shift+L</code> again to stop and process.</td>
    <td>Press <code>END</code> at any time during recording to discard the audio. No Gemini call, no clipboard change.</td>
  </tr>
</table>
 
---
 
## ✨ Why this exists
 
Typing detailed prompts for LLMs (ChatGPT, Claude, Gemini, etc.) all day is **slow and repetitive**. Your brain moves faster than your fingers — half the friction of using AI tools is just transcribing your own thoughts into a well-formed prompt.
 
**Voice Prompt removes that friction:**
 
1. 🔘 Press `Ctrl + Shift + L` anywhere on Windows
2. 🎤 Speak your idea naturally — however messy
3. 🔘 Press `Ctrl + Shift + L` again to stop
4. ✅ A polished prompt is **automatically copied to your clipboard**
5. 📋 Paste (`Ctrl + V`) into any LLM and go
No tab switching. No retyping. No fixing grammar yourself. Just **speak → paste**.
 
---
 
## 🚀 Features
 
- 🎤 **Toggle hotkey** — `Ctrl + Shift + L` to start, same to stop (no holding required)
- ❌ **Cancel hotkey** — `END` key discards a recording without sending to Gemini
- ✨ **Smart polishing** — Gemini fixes grammar, punctuation, and structure but keeps your meaning intact
- 🎯 **Floating mic indicator** — a pulsing mic icon follows your cursor while recording
- 📋 **Auto-clipboard** — your polished prompt is ready to paste the moment it's generated
- 🔔 **Minimal popups** — small notifications fade near your cursor, never block your work
- 🔄 **System tray** — runs quietly in the background, accessible anytime
- 🔌 **Auto-start on boot** — set it once and forget about it
---
 
## 🧠 How it works
 
```
┌─────────────┐    Ctrl+Shift+L    ┌─────────────┐
│    User     │ ─────────────────► │  Hotkey     │
└─────────────┘                    │  Listener   │
                                   └──────┬──────┘
                                          │
                                          ▼
                                   ┌─────────────┐
                                   │  Audio      │
                                   │  Recorder   │ (sounddevice)
                                   └──────┬──────┘
                                          │
                                          ▼
                                   ┌─────────────┐
                                   │  Gemini     │ (audio → polished
                                   │  API        │  text, single call)
                                   └──────┬──────┘
                                          │
                                          ▼
                                   ┌─────────────┐
                                   │  Clipboard  │ ───► User pastes
                                   │  + Popup    │      anywhere
                                   └─────────────┘
```
 
The whole pipeline takes ~1–2 seconds end-to-end on a decent connection.
 
---
 
## 🛠️ Tech Stack
 
| Layer | Tool | Why |
|---|---|---|
| Language | **Python 3.11+** | Fast prototyping, great audio + AI ecosystem |
| LLM | **Google Gemini 2.5 Flash** | Multimodal (audio in → text out in one call), free tier |
| UI | **PyQt5** | Frameless popups, transparent overlays, smooth animations |
| Hotkeys | **pynput** | Global keyboard listener that works app-wide |
| Tray | **pystray + Pillow** | Lightweight system tray icon |
| Audio | **sounddevice + scipy** | Mic capture and WAV export |
| Clipboard | **pyperclip** | Cross-platform clipboard access |
| Config | **python-dotenv** | Secrets in `.env`, never in code |
 
---
 
## 📋 Prerequisites
 
- **Windows 10 or 11** (Linux/Mac support is in the roadmap)
- **Python 3.11+** ([download](https://www.python.org/downloads/))
- **A working microphone**
- **A Google Gemini API key** (free tier works perfectly — see below)
---
 
## 🔑 Get a Free Gemini API Key
 
1. Visit [Google AI Studio](https://aistudio.google.com/apikey)
2. Sign in with your Google account
3. Click **Create API Key** → copy the key (looks like `AIza...`)
4. Choose a free-tier model — recommended: **`gemini-2.5-flash-preview-04-17`**
   - The free tier gives you ~15 requests per minute, plenty for personal use
> ⚠️ **Never commit your API key.** It goes in `.env` (which is git-ignored).
 
---
 
## ⚙️ Installation
 
### 1. Clone the repository
 
```bash
git clone https://github.com/<your-github-username>/voice-prompt.git
cd voice-prompt
```
 
### 2. Create a virtual environment
 
```bash
python -m venv venv
venv\Scripts\activate
```
 
You should see `(venv)` in your terminal prompt.
 
### 3. Install dependencies
 
```bash
pip install -r requirements.txt
```
 
### 4. Add your API key
 
Create a file called **`.env`** in the project root:
 
```env
GEMINI_API_KEY=your_api_key_here
```
 
> Replace `your_api_key_here` with the key you copied from Google AI Studio.
> **Do not include quotes or spaces around the key.**
 
### 5. Verify the tray icon exists
 
Make sure `assets/icon.png` is present (a 64×64 PNG). If missing, generate a default one:
 
```bash
python -c "from PIL import Image, ImageDraw; img = Image.new('RGB', (64,64), '#1a1a1a'); d = ImageDraw.Draw(img); d.ellipse((20,12,44,40), fill='#4ade80'); d.rectangle((30,40,34,52), fill='#4ade80'); d.rectangle((22,52,42,56), fill='#4ade80'); img.save('assets/icon.png')"
```
 
---
 
## ▶️ Running the App
 
### Option 1 — Terminal (recommended for first run)
 
Best for testing because errors print directly to the console:
 
```bash
venv\Scripts\activate
python -m app.main
```
 
You should see the tray icon appear in your system tray (bottom-right of taskbar — click the `^` arrow if hidden).
 
### Option 2 — Double-click `start.bat`
 
Once everything works in the terminal, use the silent launcher:
 
```batch
@echo off
cd /d "%~dp0"
start "" "venv\Scripts\pythonw.exe" "run.pyw"
```
 
Just **double-click `start.bat`** — a console window flashes briefly, then the tray icon appears. No persistent terminal window.
 
### Option 3 — Auto-start on Windows boot
 
To launch automatically every time you log into Windows:
 
1. Press `Win + R`, type `shell:startup`, press Enter
2. Right-click in the folder → **New → Shortcut**
3. **Location:** `C:\path\to\voice-prompt\venv\Scripts\pythonw.exe C:\path\to\voice-prompt\run.pyw`
4. **Name:** `Voice Prompt` → Finish
5. Right-click the shortcut → **Properties**
6. **Start in:** `C:\path\to\voice-prompt`
7. Click **OK**
Reboot to verify — the tray icon should appear within ~5 seconds of logging in.
 
---
 
## ⌨️ Keyboard Shortcuts
 
| Shortcut | Action |
|---|---|
| `Ctrl + Shift + L` | **Toggle recording** — press once to start, again to stop |
| `END` | **Cancel recording** — discards audio without calling Gemini |
 
To customize, edit `app/config.py`:
 
```python
HOTKEY_MAIN_VK = 76          # 76 = L key (Windows virtual key code)
CANCEL_HOTKEY_KEY = keyboard.Key.end   # Try Key.esc, Key.f12, etc.
```
 
---
 
## 🛑 Stopping the App
 
- **Right-click the tray icon → Quit** (cleanest)
- **Task Manager** → Details tab → end the `pythonw.exe` running `run.pyw`
---
 
## 📁 Project Structure
 
```
voice-prompt/
├── app/
│   ├── __init__.py
│   ├── main.py                 # Entry point: tray + hotkey orchestration
│   ├── config.py               # All settings (API, hotkeys, prompt template)
│   ├── recorder.py             # Push-to-talk audio capture
│   ├── gemini_client.py        # Uploads audio to Gemini, gets polished text
│   ├── popup.py                # Floating notification near cursor
│   └── recording_indicator.py  # Pulsing mic icon following cursor
├── assets/
│   └── icon.png                # 64×64 tray icon
├── .env                        # 🔒 Your API key (git-ignored)
├── .env.example                # Template for new users
├── .gitignore
├── requirements.txt
├── run.pyw                     # Console-free launcher
├── start.bat                   # Double-click launcher
└── README.md
```
 
---
 
## 🔧 Configuration Reference
 
All knobs live in **`app/config.py`**:
 
```python
GEMINI_MODEL = "gemini-2.5-flash-preview-04-17"  # Change to any free-tier model
SAMPLE_RATE = 16000                              # 16kHz is plenty for speech
MIN_RECORDING_SEC = 0.4                          # Ignore accidental taps
POPUP_DURATION_MS = 2000                         # Popup visible time
POPUP_FADE_MS = 400                              # Fade-out duration
 
SYSTEM_PROMPT = (
    "You are a prompt polisher. The user dictated a prompt via voice. "
    "Your job: fix grammar, punctuation, and sentence structure ONLY. "
    "DO NOT expand, add context, change meaning, or add new information. "
    "Return ONLY the polished prompt — no preamble, no explanation, no quotes."
)
```
 
Indicator visuals (`app/recording_indicator.py`):
 
```python
BG_COLOR = QtGui.QColor(20, 20, 20, 230)         # Background
BORDER_COLOR = QtGui.QColor(74, 222, 128, 180)   # Green border
MIC_COLOR = QtGui.QColor(74, 222, 128)           # Mic body
DOT_COLOR_RGB = (239, 68, 68)                    # Pulsing red dot
SIZE = 50                                         # Indicator size in pixels
CURSOR_OFFSET = (18, 18)                          # Distance from cursor
```
 
---
 
## 🐛 Troubleshooting
 
| Problem | Fix |
|---|---|
| Hotkey doesn't fire | Run terminal/IDE as Administrator once — `pynput` sometimes needs elevated privileges |
| `pythonw.exe` runs but no tray icon | App crashed silently — run `python -m app.main` in terminal to see the error |
| `Microphone not found` | Settings → Privacy → Microphone → allow desktop apps |
| Antivirus blocks the app | Add `pythonw.exe` (in `venv\Scripts\`) to AV exceptions — keyboard hooks look like keyloggers to AV |
| Indicator appears on wrong monitor | It uses cursor position — move cursor to the right monitor before triggering |
| Gemini API errors | Check `.env`, verify your key works at [aistudio.google.com](https://aistudio.google.com/apikey), confirm you haven't hit free-tier limits |
 
---
 
## 🗺️ Roadmap
 
- [ ] Settings UI to change hotkeys and model without editing code
- [ ] Local Whisper option (offline mode, no API key needed)
- [ ] Multi-language transcription
- [ ] Linux + macOS support
- [ ] Voice-activated mode (no hotkey, push-to-talk via wake word)
- [ ] Multiple polish styles (concise / detailed / formal)
- [ ] History panel — see and reuse recent prompts
---
 