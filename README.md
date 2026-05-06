# 🤖 AI-Powered CI/CD Pipeline Monitor

A DevOps automation tool that uses AI to automatically detect, analyze, 
and alert on CI/CD pipeline failures.

## 🚀 Features
- Automatically fetches failed pipeline logs from GitHub Actions
- Uses **Groq AI (LLaMA 3)** to analyze errors and suggest fixes
- Sends instant **Email alerts** with AI-generated fix suggestions

## 🛠️ Tech Stack
- **Python** - Core scripting
- **GitHub Actions** - CI/CD Pipeline
- **Groq AI (LLaMA 3.3)** - Log analysis
- **Gmail SMTP** - Email alerts

## ⚙️ How It Works
1. Pipeline fails on GitHub Actions
2. Python script fetches the failure logs
3. Logs are sent to Groq AI for analysis
4. AI suggests the root cause and fix
5. Alert email is sent automatically

## 📧 Sample AI Alert
> "The pipeline failed due to an assertion error in test_app.py.
> Fix: Update the assertion to match the expected value."

## 🔧 Setup & Installation
```bash
git clone https://github.com/info-s-a-g-a-r/ai-pipeline-monitor.git
cd ai-pipeline-monitor
python3 -m venv venv
source venv/bin/activate
pip install groq requests
```

## 🔑 Environment Variables
```bash
export GITHUB_TOKEN="your_github_token"
export GROQ_API_KEY="your_groq_api_key"
export GMAIL_USER="your_email@gmail.com"
export GMAIL_APP_PASSWORD="your_app_password"
```

## ▶️ Run
```bash
python3 main.py
```

## 📸 Screenshots
_(Add screenshot of email alert here)_
<img width="1425" height="592" alt="image" src="https://github.com/user-attachments/assets/6653214e-c6c5-4fc2-9e60-0d476dfb3140" />


## 👨‍💻 Author
**Sagar** - Cloud DevOps Engineer
