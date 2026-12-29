# 🎓 Student Math Score Predictor

An End-to-End Machine Learning Regression Project that predicts a student's **Math Score** based on their personal educational information, Reading Score, and Writing Score.

## 🚀 Live Application

**Try the application here:**

[🌐 Student Math Score Predictor – Live App](https://math-score-predictor-2026.streamlit.app/)

You can enter individual student details or upload a CSV file to generate predictions for multiple students.

---

## 📌 Project Overview

The objective of this project is to build a complete Machine Learning pipeline that predicts students' mathematics performance using various student-related features.

The project covers the complete ML workflow, from data ingestion and preprocessing to model training, evaluation, and deployment.

## ✨ Features

- **Single Student Prediction:** Enter student information and predict their Math Score.
- **Bulk CSV Prediction:** Upload a CSV file to predict scores for multiple students.
- **Download Predictions:** Download the generated prediction results as a CSV file.
- **Data Preprocessing:** Handle missing values, categorical features, and numerical features.
- **Model Evaluation:** Compare multiple regression algorithms.
- **MLflow Tracking:** Track model experiments and performance.
- **Web Deployment:** Publicly accessible application using Streamlit Community Cloud.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming Language |
| NumPy | Numerical Operations |
| Pandas | Data Manipulation |
| Scikit-learn | Machine Learning & Preprocessing |
| Matplotlib / Seaborn | Data Visualization |
| XGBoost | Gradient Boosting Model |
| CatBoost | Gradient Boosting Model |
| MLflow | Experiment Tracking |
| Streamlit | Web Application |
| Git & GitHub | Version Control |
| Pickle | Model Serialization |

## 🤖 Machine Learning Algorithms

The following regression algorithms were evaluated:

1. Linear Regression
2. Decision Tree Regressor
3. Random Forest Regressor
4. Gradient Boosting Regressor
5. XGBoost Regressor
6. CatBoost Regressor
7. AdaBoost Regressor

**Best Model:** Linear Regression

**R² Score:** 0.8804 (approximately 88.04%) on the evaluation dataset.

## 📊 Dataset Information

The dataset contains student-related information.

### Input Features

- Gender
- Race / Ethnicity
- Parental Level of Education
- Lunch
- Test Preparation Course
- Reading Score
- Writing Score

### Target Variable

- Math Score

## ⚙️ Project Workflow

1. Data Ingestion
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Handling Missing Values
5. Encoding Categorical Features
6. Feature Scaling
7. Model Training
8. Hyperparameter Tuning using GridSearchCV
9. Model Evaluation using R² Score
10. MLflow Experiment Tracking
11. Model Serialization using Pickle
12. Streamlit Web Application Development
13. Deployment using Streamlit Community Cloud

## 📂 Project Structure

```text
1st-ML-Project/
│
├── artifacts/
│   ├── model.pkl
│   ├── preprocessor.pkl
│   ├── train.csv
│   └── test.csv
│
├── notebook/
│   └── data/
│       └── raw.csv
│
├── src/
│   └── mlproject/
│       ├── components/
│       │   ├── data_ingestion.py
│       │   ├── data_transformation.py
│       │   └── model_tranier.py
│       │
│       ├── utils.py
│       ├── exception.py
│       └── logger.py
│
├── streamlit_app.py
├── app.py
├── requirements.txt
├── setup.py
├── README.md
└── .gitignore
```

## 💻 Run Locally

### 1. Clone the Repository

```bash
git clone https://github.com/AyushKhandelwal501/1st-ML-Project-.git
```

### 2. Navigate to Project Directory

```bash
cd "1st-ML-Project-"
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

**Mac / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Streamlit Application

```bash
streamlit run streamlit_app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## 🌐 Deployment

This project is deployed using **Streamlit Community Cloud**.

Live Application:

https://math-score-predictor-2026.streamlit.app/

## 👨‍💻 Author

**Ayush Khandelwal**

- GitHub: [AyushKhandelwal501](https://github.com/AyushKhandelwal501)
- Project Repository: [1st ML Project](https://github.com/AyushKhandelwal501/1st-ML-Project-)

---

⭐ If you find this project interesting, feel free to explore the repository and try the live application!

**Built with Python and Machine Learning.**