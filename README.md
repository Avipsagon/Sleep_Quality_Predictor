# 🌙 Sleep Quality Predictor

A Machine Learning-based web application that predicts a person's sleep quality based on lifestyle and health-related factors.

## 📌 Project Overview

Sleep Quality Predictor is designed to estimate sleep quality using factors such as sleep duration, stress level, physical activity, age, occupation, BMI category, and daily steps.

The project uses Machine Learning techniques to analyse these factors and predict a sleep quality score. It also provides a user-friendly web interface where users can enter their details, view predictions, and track their prediction history.

## 🎯 Objectives

- Predict sleep quality using lifestyle-related factors.
- Explore the relationship between lifestyle habits and sleep quality.
- Apply Machine Learning for classification.
- Develop an interactive and user-friendly web application.

## ⚙️ Technologies Used

- **Programming Language:** Python
- **Machine Learning:** Scikit-learn
- **Data Processing:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Web Framework:** Streamlit
- **Model Serialization:** Joblib
- **Development Tools:** Google Colab, VS Code
- **Version Control:** GitHub

## 📊 Dataset

The project uses two datasets containing information related to sleep patterns, lifestyle habits, and health factors.

The Sleep Health and Lifestyle Dataset includes attributes such as:

- Age
- Gender
- Occupation
- Sleep Duration
- Quality of Sleep
- Physical Activity Level
- Stress Level
- BMI Category
- Daily Steps
- Sleep Disorder

The target variable is **Quality of Sleep**, with scores ranging from 4 to 9.

## 🤖 Machine Learning Model

- **Algorithm:** Decision Tree Classifier
- **Learning Type:** Supervised Learning
- **Problem Type:** Classification
- **Target Variable:** Quality of Sleep

The trained model is saved using Joblib and integrated into the Streamlit application.

### Model Evaluation

| Metric | Score |
|---|---:|
| Accuracy | 96.92% |
| Precision | 97.16% |
| Recall | 96.92% |
| F1 Score | 96.81% |

*These are the evaluation results from the reduced Decision Tree model.*

## ✨ Application Features

- Interactive user input section.
- Sleep quality prediction.
- Modern Light and Dark themes.
- Visual prediction result with a circular score indicator.
- Prediction category: Excellent, Good, Moderate, or Poor.
- Prediction history with summary statistics.
- Graphical representation of prediction history.
- Reset input functionality.
- Clear prediction history option.

## 📁 Project Structure

```text
Sleep_Quality_Predictor/
│
├── app.py
├── sleep_quality_final_model.pkl
├── requirements.txt
└── README.md
```

## 🔮 Future Scope

- Incorporate additional lifestyle and health-related features.
- Explore other Machine Learning algorithms.
- Improve model generalization and prediction accuracy.
- Provide more detailed sleep-related insights and recommendations.
- Enhance the application with additional visualizations.

## 🌐 Live Demo

Check out the live application here: [Sleep Quality Predictor](https://sleepqualitypredictor-vyxdrwpnefixif8yw9tfzl.streamlit.app/)

## 👩‍💻 Project Purpose

This project was developed as part of an academic Machine Learning project to understand data preprocessing, exploratory data analysis, feature selection, model development, evaluation, and deployment of a Machine Learning-based web application.

---

**Sleep Quality Predictor — Understanding Sleep Through Machine Learning.** 🌙
