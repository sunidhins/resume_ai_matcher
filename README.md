# Smart Resume Screening & Job Match Predictor

An AI-powered resume screening system built using **Python, Scikit-learn, Streamlit, and NLP**. The application compares resumes with a job description and generates a match score using **TF-IDF vectorization** and **Cosine Similarity**.

---

## 🚀 Features

* Upload a job description
* Upload multiple resumes
* AI-based resume matching
* Candidate ranking leaderboard
* Match score visualization with charts
* Skill comparison dashboard
* Dark themed professional UI

---

## 🛠️ Tech Stack

* **Python**
* **Streamlit**
* **Scikit-learn**
* **Pandas**
* **Plotly Express**
* **PyPDF2**
* **NLTK**

---

## 📂 Project Structure

```text
resume_ai_matcher/
│
├── app.py
├── README.md
├── requirements.txt
│
├── data/
│   ├── job_description.txt
│   ├── resume1.txt
│   ├── resume2.txt
│   └── resume3.txt
│
├── models/
│   └── skill_keywords.py
│
└── utils/
    ├── text_cleaner.py
    └── pdf_reader.py
```

## 📊 Sample Output

* **resume1.txt → ~95% match**
* **resume2.txt → ~85% match**
* **resume3.txt → ~80% match**

The application displays:

* Top candidate
* Match percentage
* Leaderboard table
* Bar chart comparison
* Match status (Excellent / Good / Needs Improvement)

---

## 🧠 Machine Learning Workflow

1. Extract resume text
2. Clean and preprocess text
3. Convert text to TF-IDF vectors
4. Compute cosine similarity
5. Rank candidates by similarity score

---

## 💼 Resume Highlights

* Developed an AI-based resume screening system using NLP and machine learning.
* Implemented TF-IDF vectorization and cosine similarity for candidate matching.
* Built an interactive Streamlit dashboard with leaderboard and analytics.
* Designed a multi-resume comparison system for recruitment assistance.

---

## 🎯 Future Enhancements

* PDF resume upload support
* Automatic skill extraction using NLP
* Resume recommendation engine
* ATS score prediction
* Deployment on Streamlit Cloud

---

## 👩‍💻 Author

**Sunidhi N S**

Electronics & Communication Engineering Student
Python | AI/ML | NLP | Data Analytics | Streamlit

GitHub: https://github.com/sunidhins
