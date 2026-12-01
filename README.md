<div align="center">
  <h1>📉 Telecom Customer Churn Prediction (SVM)</h1>
  <p>A supervised Machine Learning classification model built with <b>Scikit-Learn</b> using a <b>Support Vector Machine (Linear SVC)</b> to identify telecom customers at risk of churning based on their <b>Age</b> and <b>Monthly Charges</b>.</p>

  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" />
  <img src="https://img.shields.io/badge/NumPy-013243?style=for-the-badge&logo=numpy&logoColor=white" />
  <img src="https://img.shields.io/badge/Algorithm-Linear_SVM-FF2E2E?style=for-the-badge" />
</div>

---

## 🎯 Problem Statement

A telecommunication company wants to reduce customer churn by identifying customers who are most likely to leave. Using historical customer attributes—**Age** and **Monthly Charges**—the model predicts whether a customer will **stay (`0`)** or **churn (`1`)**.

---

## ⚙️ How It Works

1. **Data Preparation:** Loads customer records (`age`, `monthly_charges`, `churn`) into a Pandas DataFrame.
2. **Train-Test Split:** Splits the dataset into 80% training and 20% testing sets (`random_state=42`).
3. **Model Training & Evaluation:** Trains a Linear Support Vector Classifier (`SVC(kernel='linear', C=1.0)`) and evaluates performance using `accuracy_score` and `classification_report`.
4. **Interactive Prediction:** Takes a customer's name, age, and monthly recharge charges via terminal input and predicts whether the customer will stay or churn.

---

## 🛠️ Tech Stack

- **Language:** Python 3
- **Libraries:** `numpy`, `pandas`, `scikit-learn` (`SVC`, `train_test_split`, `accuracy_score`, `classification_report`)

---

## 🚀 Installation & Usage

```bash
git clone [https://github.com/KiafAhmadKhan/company-wants-to-reduce-the-costomer-chrn.git](https://github.com/KiafAhmadKhan/company-wants-to-reduce-the-costomer-chrn.git)
cd company-wants-to-reduce-the-costomer-chrn
pip install numpy pandas scikit-learn
python main.py

(Replace main.py with your actual .py filename.)

Example Input
Plaintext
enter costommer name: Rahul
enter costomer age: 30
enter monthly charges on rechage: 70
coustomer will not stay

👨‍💻 Author
Kaif Ahmad Khan
