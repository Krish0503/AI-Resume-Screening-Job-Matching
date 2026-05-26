<div align="center">

# 🤖 AI Resume Screening & Job Matching System

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-Visit_Site-667eea?style=for-the-badge)](https://ai-resume-screening-job-matching.onrender.com/)
[![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)](https://flask.palletsprojects.com)
[![scikit-learn](https://img.shields.io/badge/Scikit--Learn-ML-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white)](https://scikit-learn.org)

An intelligent resume screening tool that uses **NLP** and **Machine Learning** to match resumes against job descriptions — giving you an instant compatibility score.

[Live Demo](https://ai-resume-screening-job-matching.onrender.com/) • [Features](#-features) • [How It Works](#-how-it-works) • [Installation](#-installation) • [Tech Stack](#-tech-stack)

</div>

---

## 📸 Screenshots

<div align="center">

| Home Page | Resume Upload | Match Result |
|:---------:|:------------:|:------------:|
| ![Home](screenshots/Home.png) | ![Upload](screenshots/ResumeUpload.png) | ![Result](screenshots/Result.png) |

</div>

---

## ✨ Features

- 📄 **Resume Upload** — Supports both **PDF** and **DOCX** file formats
- 🧠 **AI-Powered Matching** — Uses TF-IDF Cosine Similarity for intelligent content comparison
- 🎯 **Skill Extraction** — Automatically detects 70+ technical and soft skills
- 📊 **Match Score** — Provides a percentage-based compatibility score with categories:
  - 🟢 **Great Match** (85%+)
  - 🟩 **Good Match** (70–84%)
  - 🟡 **Average Match** (40–69%)
  - 🔴 **Poor Match** (Below 40%)
- 🎨 **Clean UI** — Modern, responsive interface with gradient design
- 🌐 **Live Deployment** — Deployed and accessible on Render

---

## 🧠 How It Works

```
Resume (PDF/DOCX)  ──►  Text Extraction  ──►  NLP Preprocessing  ──┐
                                                                     ├──►  Match Score
Job Description    ──►  Text Cleaning    ──►  NLP Preprocessing  ──┘
```

1. **Text Extraction** — Reads resume content from PDF (PyPDF2) or DOCX (python-docx)
2. **NLP Preprocessing** — Converts text to lowercase, removes punctuation & stopwords using NLTK
3. **TF-IDF Vectorization** — Transforms both texts into numerical vectors using Term Frequency-Inverse Document Frequency
4. **Cosine Similarity** — Measures the angle between the two TF-IDF vectors to determine content similarity
5. **Skill Matching** — Extracts and compares recognized skills from both texts
6. **Final Score** — Combines TF-IDF similarity (60%) and skill match (40%) into a weighted score

---

## 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| **Python 3.12** | Core programming language |
| **Flask** | Lightweight web framework |
| **scikit-learn** | TF-IDF vectorization & cosine similarity |
| **NLTK** | Natural language preprocessing & stopword removal |
| **PyPDF2** | PDF text extraction |
| **python-docx** | DOCX text extraction |
| **Gunicorn** | Production WSGI server |
| **HTML/CSS** | Frontend UI |

---

## 🚀 Installation

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)

### Setup

```bash
# 1. Clone the repository
git clone https://github.com/Krish0503/AI-Resume-Screening-Job-Matching.git
cd AI-Resume-Screening-Job-Matching

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python app.py
```

The app will be running at **http://127.0.0.1:5000**

---

## 📁 Project Structure

```
AI-Resume-Screening-Job-Matching/
├── app.py                 # Flask application entry point
├── matcher.py             # TF-IDF + skill matching logic
├── resume_parser.py       # PDF/DOCX text extraction & NLP preprocessing
├── requirements.txt       # Python dependencies
├── build.sh               # Render deployment build script
├── render.yaml            # Render deployment configuration
├── templates/
│   └── index.html         # Main UI template
├── static/
│   └── style.css          # Stylesheet
├── sample_resumes/        # Sample resume & job description for testing
│   ├── SampleResume.pdf
│   └── SampleJobDescription.docx
└── screenshots/           # App screenshots
    ├── Home.png
    ├── ResumeUpload.png
    └── Result.png
```

---

## 🔮 Future Improvements

- [ ] Support for more file formats (TXT, RTF)
- [ ] Detailed skill gap analysis report
- [ ] Multiple resume batch processing
- [ ] Job role recommendation engine
- [ ] Resume improvement suggestions using AI
- [ ] User authentication & history tracking

---

## 📝 License

This project is open source and available for personal and educational use.

---

<div align="center">

**⭐ If you found this project helpful, give it a star!**

Made with ❤️ by [Krish](https://github.com/Krish0503)

</div>