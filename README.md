# 🚀 Topic Explainer – AI-Powered Learning Assistant

<p align="center">
  <b>Turn any learning topic into a structured roadmap with the power of Generative AI.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Flask-Web_Framework-000000?style=for-the-badge&logo=flask&logoColor=white" />
  <img src="https://img.shields.io/badge/Google-Gemini_AI-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Development-orange?style=for-the-badge" />
</p>

---

## 📌 About The Project

**Topic Explainer** is a Generative AI-powered learning application designed to help students and beginners plan their learning journey more effectively.

Instead of spending hours searching for what to learn and in which order, users can simply enter a topic, select their current skill level, and generate a structured learning roadmap using Google's Gemini AI.

The application organizes complex subjects into manageable modules, provides learning objectives and subtopics, and suggests practical projects to help learners get started.

It also allows users to download their generated learning roadmap as a professionally formatted PDF.

### 🎯 Project Objective

To make self-learning easier, more structured, and accessible by using Generative AI to create personalized learning roadmaps.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🤖 AI-Powered Generation | Uses Google Gemini to generate learning roadmaps. |
| 📚 Structured Roadmaps | Organizes topics into 6–12 learning modules. |
| 🎓 Skill-Level Selection | Supports beginner and other selected learning levels. |
| 📝 Subtopic Breakdown | Provides 3–6 subtopics for each module. |
| 💡 Practical Projects | Suggests two hands-on projects. |
| 📄 PDF Export | Download generated responses as PDF files. |
| ⚡ Simple Interface | Easy-to-use Flask-based web application. |

---

## 🖥️ How It Works

```mermaid
flowchart TD
    A([Start Application]) --> B[Enter Learning Topic]
    B --> C[Select Skill Level]
    C --> D[Submit Request]
    D --> E[Flask Backend]
    E --> F[AI Service]
    F --> G[Google Gemini API]
    G --> H[Generate Learning Roadmap]
    H --> I[Display Response]
    I --> J{Choose Action}
    J -->|View| K[Read Roadmap]
    J -->|Download| L[Generate PDF]
    L --> M[Download PDF]
    K --> N([End])
    M --> N
```

---

## 🏗️ System Architecture

The application follows a simple modular architecture.

```mermaid
flowchart TB
    subgraph Frontend
        A[HTML Templates]
        B[CSS and Static Assets]
    end

    subgraph Backend
        C[Flask Application]
        D[Request Validation]
        E[PDF Generator]
    end

    subgraph AI_Layer
        F[AI Service]
        G[Google Gemini API]
    end

    H[(PDF Output)]

    A --> C
    B --> A
    C --> D
    D --> F
    F <--> G
    C --> E
    E --> H
```

### 🔍 Architecture Explanation

1. **Frontend:** Collects the learning topic and skill level from the user.
2. **Flask Backend:** Handles incoming requests and validates user input.
3. **AI Service:** Creates prompts and communicates with the Gemini API.
4. **Google Gemini:** Generates structured learning roadmaps.
5. **PDF Generator:** Converts the generated Markdown response into a downloadable PDF.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| Google Gemini API | AI-powered content generation |
| Google Gen AI SDK | Gemini API integration |
| HTML5 | Frontend structure |
| CSS3 | Frontend styling |
| ReportLab | PDF generation |
| python-dotenv | Environment variable management |

---

## 📂 Project Structure

```text
Topic-Explainer/
│
├── services/
│   └── ai_service.py       # Gemini AI integration
│
├── static/
│   ├── css/                # Stylesheets (if organized here)
│   └── images/             # Static images (if present)
│
├── templates/
│   └── index.html          # Main application interface
│
├── app.py                 # Flask application entry point
├── .env                   # Environment variables (not committed)
├── .gitignore
├── requirements.txt       # Python dependencies
└── README.md              # Project documentation
```

---

## ⚙️ Installation & Setup

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/karan-codes45/Topic-Explainer.git
```

### 2. Navigate to the Project Directory

```bash
cd Topic-Explainer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

If you don't have a requirements file yet, install:

```bash
pip install flask python-dotenv google-genai reportlab
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
FLASK_SECRET_KEY=your_secret_key
FLASK_DEBUG=true
```

**Get your Gemini API key:** https://aistudio.google.com/apikey

Replace the placeholder values with your actual credentials.

### 6. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

---

## 📸 Application Workflow

1. Enter a topic you want to learn.
2. Choose your current learning level.
3. Generate your personalized roadmap.
4. Explore the modules and subtopics.
5. Download the generated roadmap as a PDF.

---

## 🔐 Security Notes

- Keep your Gemini API key inside the `.env` file.
- Never upload `.env` or API credentials to GitHub.
- Use a strong Flask secret key.
- Disable Flask debug mode in production.

---

## 🚀 Future Improvements

The project can be extended into a complete AI-powered learning platform.

- [ ] AI Tutor – Explain every topic step by step.
- [ ] Interactive Learning – Ask questions and receive AI-generated explanations.
- [ ] Code Examples – Provide practical programming examples.
- [ ] Interactive Quizzes – Test understanding after each topic.
- [ ] Learning Progress – Track completed modules and topics.
- [ ] Revision Notes – Generate quick revision material.
- [ ] Personalized Learning – Adapt explanations according to learner performance.

---

## 🎓 Learning Outcomes

Building this project provides practical experience with:

- Generative AI and Large Language Models (LLMs).
- API integration using Google's Gemini API.
- Prompt engineering.
- Flask application development.
- Python backend development.
- Markdown processing and PDF generation.
- Environment variable management.

---

## 👨‍💻 Author

**Karan Pawar**

Computer Science Graduate | Python | Generative AI | Data Analytics

<p align="left">
  <a href="https://github.com/karan-codes45">
    <img src="https://img.shields.io/badge/GitHub-Profile-181717?style=for-the-badge&logo=github" />
  </a>
</p>

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>

<p align="center">
  <b>Built with Python, Flask & Google Gemini AI ❤️</b>
</p>
