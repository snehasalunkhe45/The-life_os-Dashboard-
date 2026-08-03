# 🧘‍♂️ The "Life-OS" Wellbeing Dashboard

```console
$ ./life-os --status
[INFO] Initializing Wellbeing Matrix...
[INFO] Digital Tracker Activated.
[WARN] Doomscrolling detected... engaging Life Coach AI.
```

## 📊 Overview
Life-OS is a modern, personalized SaaS dashboard designed to combat digital addiction. Built with **Streamlit**, it aggregates daily screen time data and feeds it into the **Gemini API** for brutal-but-fair lifestyle coaching. 

Instead of just telling you to putting your phone down, Life-OS acts as a digital mirror. It analyzes your habits, diagnoses problem areas (like excessive social media or entertainment use), and provides specific, real-world alternatives to mindless scrolling.

## ✨ Features
- **Data Pipeline**: Ingests realistic 14-day tracking data using Pandas.
- **Command Center UI**: A sleek, professional dashboard featuring KPI metrics, dynamic delta indicators (inversed for screen time goals), and an interactive 14-day trend visualization.
- **AI Actionable Intelligence**: Summarizes data and prompts Gemini to provide holistic, structured coaching advice based on your exact app usage.
- **The Guilt-Trip Avatar (Innovation)**: Dynamically generates AI artwork via Pollinations to creatively reflect your screen time performance (e.g., a lazy zombie vs. a focused warrior).

## 🚀 Getting Started

```console
$ git clone https://github.com/your-username/Life-OS.git
$ cd Life-OS
$ python -m venv venv
$ source venv/bin/activate  # On Windows: venv\Scripts\activate
$ pip install -r requirements.txt
```

### 🔑 Environment Variables
Create a `.env` file in the root directory (do not commit this file to GitHub) and add your Gemini API Key:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

## 💻 Usage
Run the dashboard locally:
```console
$ streamlit run app.py
```

## 🛠️ Tech Stack
- **Frontend/UI**: Streamlit
- **Data Processing**: Pandas
- **AI Integration**: Gemini (google-genai)
- **Image Generation**: Pollinations API

---
*“Your phone is a tool. Don’t let it use you.”*
