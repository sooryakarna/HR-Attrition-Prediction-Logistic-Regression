# HR-Attrition-Prediction-Logistic-Regression
A Machine Learning project that predicts employee attrition using Logistic Regression based on IBM HR Analytics dataset.
# HR Attrition Prediction using Logistic Regression

## 📌 Project Overview
This project predicts whether an employee is likely to leave the company using a Logistic Regression model.

The model is trained using the IBM HR Analytics Employee Attrition dataset.

---

## 🧠 Machine Learning Details

- Algorithm: Logistic Regression
- Problem Type: Binary Classification
- Target Variable: Attrition (Yes/No)
- Evaluation Metrics:
  - Accuracy Score
  - Confusion Matrix

---

## 📊 Dataset Information

Dataset: IBM HR Employee Attrition Dataset

Features Used:
- Age
- DailyRate
- DistanceFromHome
- Education
- OverTime

Target:
- Attrition (0 = No, 1 = Yes)

---

## ⚙️ Project Workflow

1. Load dataset using Pandas
2. Perform basic data exploration
3. Handle categorical variables using get_dummies()
4. Convert target column to numeric
5. Split data into training and testing sets
6. Train Logistic Regression model
7. Evaluate model performance
8. Save trained model using Pickle

---

## 📂 Project Structure

```
HR-Attrition-Prediction-Logistic-Regression/
│── attrition.py
│── ibm_hr_employee-attrition.csv
│── attrition_model.pkl
│── README.md
│── requirements.txt
```

---

## ▶️ How to Run

### Step 1: Clone Repository
```
git clone https://github.com/your-username/HR-Attrition-Prediction-Logistic-Regression.git
cd HR-Attrition-Prediction-Logistic-Regression
```

### Step 2: Install Requirements
```
pip install -r requirements.txt
```

### Step 3: Run Script
```
python attrition.py
```

---

## 📈 Model Output

The script prints:

- Dataset information
- Accuracy score
- Confusion matrix
- Generates a saved model file:
  attrition_model.pkl

---

## 🧪 Sample Output

Accuracy: ~0.80 – 0.85  
Confusion Matrix: 2x2 matrix showing TP, TN, FP, FN

---

## 💾 Model Saving

The trained model is saved as:

```
attrition_model.pkl
```

This model can later be deployed using Streamlit or other web frameworks.

---

## 👩‍💻 Author
Ganavi
