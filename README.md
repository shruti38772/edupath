# EduPath AI: Personalized Career & Education Advisor 🎓

**EduPath AI** is a research-driven prototype designed to help students from government colleges and rural areas make data-driven career decisions. It combines **Machine Learning**, **Psychometric Aptitude Testing**, and **Regional Education Data** into a single, easy-to-use platform.

---

## 🚀 Key Features

- **Personalized Student Profiling:** Collects academic history and primary interests.
- **Detailed Aptitude Test:** A 12-question scientific quiz covering Logical, Numerical, Verbal, and Creative reasoning.
- **ML Recommendation Engine:** Uses a **Random Forest Classifier** to predict the most suitable career path with a confidence score.
- **Interactive Career Roadmaps:** Step-by-step guidance for every recommended career.
- **Government College Directory:** A searchable database of regional government institutions in Maharashtra.
- **Secure Login System:** Pre-configured dummy accounts for testing and demonstration.

---

## 🛠️ Tech Stack

- **Frontend:** Streamlit (Python-based Web Framework)
- **Machine Learning:** Scikit-learn (Random Forest Classifier)
- **Data Visualization:** Plotly (Radar Charts)
- **Data Handling:** Pandas & NumPy
- **Storage:** JSON (User Auth) & CSV (College Directory)

---

## 📂 Project Structure

```text
career-advisor-prototype/
├── app.py                # Main Streamlit Application UI
├── model_engine.py       # ML Training & Prediction Logic
├── careers.json          # Career Roadmaps & Descriptions
├── colleges.csv          # Regional Government College Data
├── users.json            # Dummy Login Credentials
├── requirements.txt      # Python Dependencies
└── career_model.pkl      # Trained ML Model (Generated)
```

---

## ⚙️ Installation & Setup

1. **Clone or Download** the project folder.
2. **Install Requirements:**
   ```bash
   pip install -r requirements.txt
   ```
3. **Train the Model (Initial Run):**
   ```bash
   python model_engine.py
   ```
4. **Launch the App:**
   ```bash
   streamlit run app.py
   ```

---

## 🔑 Test Credentials

| Username | Password | Role |
| :--- | :--- | :--- |
| **admin** | `admin123` | Administrator |
| **rahul** | `rahul123` | Student |
| **student** | `pass123` | General User |

---

## 📈 Future Scope

- **AI Chatbot:** Integrated career mentor for 24/7 guidance.
- **Scholarship Finder:** Automated matching with government schemes.
- **Resume Builder:** Auto-generating resumes based on recommended paths.
- **Real-time Data:** API integration with university admission portals.

---
**Developed for:** Research Prototype (Social Impact & AI in Education)
