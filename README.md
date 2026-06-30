# 🪐 Nova AI - Personal Assistant

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8%20%7C%203.9%20%7C%203.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54" alt="Python Version"/>
  <img src="https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi" alt="FastAPI"/>
  <img src="https://img.shields.io/badge/Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white" alt="Windows Support"/>
  <img src="https://img.shields.io/badge/license-MIT-green?style=for-the-badge" alt="MIT License"/>
</p>

<p align="center">
  <b>Nova</b> is a highly interactive, modern AI Personal Assistant running locally on your computer. It provides system automation and web query tools through two clean interfaces: a colorized <b>Command Line Interface (CLI)</b> and a responsive, glassmorphic <b>Web Dashboard</b>.
</p>

---

## 📋 Table of Contents
- [🌟 Key Features](#-key-features)
- [📐 System Architecture](#-system-architecture)
- [📂 Project Structure](#-project-structure)
- [🚀 Installation & Setup](#-installation--setup)
  - [1. Clone and Navigate](#1-clone-and-navigate)
  - [2. Initialize Virtual Environment](#2-initialize-virtual-environment)
  - [3. Install Dependencies](#3-install-dependencies)
- [💻 Usage Guide](#-usage-guide)
  - [Mode A: Command Line Interface](#mode-a-command-line-interface)
  - [Mode B: Web Dashboard (Recommended)](#mode-b-web-dashboard-recommended)
- [🗣️ Command Reference](#️-command-reference)
- [🔧 Troubleshooting](#-troubleshooting)
- [📜 License](#-license)
- [🤝 Contributing](#-contributing)

---

## 🌟 Key Features

| Category | Feature Description | Core Module / Library |
| :--- | :--- | :--- |
| **System Info** | Real-time tracking of CPU, RAM, and Disk storage. | `psutil` |
| **App Launcher** | Launch Notepad, Calculator, Paint, and Command Prompt directly. | `subprocess` |
| **Web Browser** | Open search terms on Google or navigate to specific websites. | `webbrowser` |
| **Knowledge Base** | Query Wikipedia summaries for biographies, concepts, and facts. | `wikipedia-api` |
| **Math Solver** | Solve mathematical arithmetic statements safely. | Safe Python Evaluation |
| **Voice Engine** | Offline Text-to-Speech (TTS) and Google Speech-to-Text (STT). | `pyttsx3` / `SpeechRecognition` |
| **Dashboard** | Dynamic Glassmorphism Web Interface with voice & telemetry. | `FastAPI` / HTML5 / CSS3 / JS |

---

## 📐 System Architecture

Below is the conceptual architecture showing how user inputs route through Nova's engines to interact with system elements and APIs.

```mermaid
graph TD
    classDef client fill:#0d1123,stroke:#00f0ff,stroke-width:2px,color:#fff;
    classDef core fill:#1c103a,stroke:#bd00ff,stroke-width:2px,color:#fff;
    classDef sys fill:#0e2a20,stroke:#10b981,stroke-width:2px,color:#fff;

    subgraph ClientInterfaces["User Interfaces"]
        UI_Web["Web Dashboard (HTML/CSS/JS)"]:::client
        UI_CLI["Interactive CLI (Rich/Console)"]:::client
    end

    subgraph CoreEngine["Nova Core Engines"]
        Speech["Speech Engine (speech_engine.py)<br/>• pyttsx3 (Offline TTS)<br/>• SpeechRecognition (STT)"]:::core
        Router["Assistant Router (assistant.py)<br/>• Intent Parser<br/>• Command Matcher"]:::core
        Actions["Action Handlers (actions.py)<br/>• Time & Calculations<br/>• App Launcher<br/>• Scrapers"]:::core
    end

    subgraph TargetSystem["Local System & Web APIs"]
        Sys_OS["Operating System Processes<br/>• subprocess (Notepad, Calc, Paint)"]:::sys
        Sys_Web["WebBrowser Module<br/>• webbrowser (Google Search, Links)"]:::sys
        Sys_Stats["System Resources Monitor<br/>• psutil (CPU, RAM, Disk)"]:::sys
        API_Wiki["Wikipedia API<br/>• wikipedia-api (Queries)"]:::sys
    end

    %% Routing
    UI_Web <-->|REST API / WebSpeech| Router
    UI_CLI <-->|Speech Engine| Router
    Speech <-->|Audio Interface| Router
    Router --> Actions
    Actions --> Sys_OS
    Actions --> Sys_Web
    Actions --> Sys_Stats
    Actions --> API_Wiki
```

---

## 📂 Project Structure

```text
AI-Personal-Assistant/
├── actions.py           # Core actions (launch apps, fetch time, monitor resources)
├── assistant.py         # Main command router & rule engine (intent matching)
├── speech_engine.py     # Python offline speech synthesizers and listeners
├── cli.py               # Colorized CLI console application
├── app.py               # FastAPI web backend server
├── verify.py            # Automated unit testing suite
├── requirements.txt     # Python dependency lists
├── LICENSE              # MIT License
├── .gitignore           # Git ignore definitions
└── static/              # Dashboard Web Frontend assets
    ├── index.html       # Web structure
    ├── style.css        # Glassmorphic & dark-neon styles
    └── script.js        # WebSpeech API integration & REST polling
```

---

## 🚀 Installation & Setup

Follow these steps to configure and run the project locally.

### 1. Clone and Navigate
Open your terminal and navigate to the project directory:
```bash
cd "e:\Kodbud Internships Tasks\AI Personal Assistant"
```

### 2. Initialize Virtual Environment
It is highly recommended to use a virtual environment to manage dependencies:
* **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .venv\Scripts\Activate.ps1
  ```
* **Windows (Command Prompt):**
  ```cmd
  python -m venv .venv
  .venv\Scripts\activate
  ```
* **macOS / Linux:**
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 💻 Usage Guide

### Mode A: Command Line Interface
Run the CLI console directly from your terminal:
```bash
python cli.py
```
* **Option 1 (Voice Mode):** Nova will listen to your microphone, transcribe the text, run the matched command, and speak the reply.
* **Option 2 (Text Mode):** Type commands directly into the prompt.

### Mode B: Web Dashboard (Recommended)
Start the FastAPI server:
```bash
python app.py
```
Then, open your web browser and navigate to:
👉 **[http://localhost:8000](http://localhost:8000)**

* **Voice Inputs:** Click the pulsing purple microphone button to speak commands (uses the browser's built-in Web Speech API).
* **Quick Controls:** Launch apps like Notepad, Paint, or open Google directly from the quick actions grid.
* **System Monitor:** View real-time animated meters reflecting CPU, RAM, and Disk space.

---

## 🗣️ Command Reference

| Category | Example Phrases | Expected Response / Behavior |
| :--- | :--- | :--- |
| **System Apps** | *“open notepad”*, *“launch calculator”* | Starts the application process on your host OS. |
| **Web Browsing** | *“open google”*, *“open github.com”* | Opens the browser with the requested domain. |
| **Search Engine** | *“search for Python tutorials”* | Performs a Google search for the term in a new tab. |
| **Wikipedia** | *“who is Isaac Newton?”*, *“what is AI?”* | Returns a concise Wikipedia summary block. |
| **Mathematics**| *“solve (50 + 50) * 2”*, *“calculate 105 / 5”*| Performs arithmetic evaluation and displays results. |
| **System Info** | *“system status”*, *“cpu usage”* | Displays stats on CPU, Memory, and Disk space. |
| **Greetings** | *“hello”*, *“how are you?”*, *“what is your name”*| Answers with custom interactive chatbot responses. |

---

## 🔧 Troubleshooting

### 1. Web browser/Notepad is not opening from the Web Dashboard
* **Cause:** The server might be running in a background session or standard service account.
* **Solution:** Close the server process and launch it again from your own user console (`python app.py`). This gives the server permission to launch GUI apps inside your interactive session.

### 2. PyAudio installation fails (CLI microphone support)
* **Cause:** Missing C++ compilers or portaudio configuration.
* **Solution:** If using the **Web Dashboard**, PyAudio is not required as it runs native browser Speech Recognition instead. If you want PyAudio in the CLI on Windows, install it using pip:
  ```bash
  pip install pyaudio
  ```
  On Windows, pre-compiled wheels are automatically pulled down for Python 3.8-3.13.

### 3. Wikipedia API gives a User-Agent warning
* **Cause:** Wikimedia requires custom User-Agents to prevent bot blocks.
* **Solution:** This is already pre-configured in `actions.py` with `NovaPersonalAssistant/1.0`.

---

## 📜 License
This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing
Contributions, issues, and feature requests are welcome! Feel free to open a pull request or submit issues on the project page.

<p align="center">Made with ❤️ by <b><a href="https://github.com/dhanish0711/">Dhanish Ladwani</a></b></p>
