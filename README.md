# 🎓 CGPA to Package Predictor

> 🚀 A professional Machine Learning web application that predicts student placement packages based on CGPA, featuring an interactive dashboard and real-time analytics.

---

## 📌 Project Overview

The **CGPA to Package Predictor** is an end-to-end Machine Learning project designed to estimate placement salaries (in LPA) using academic performance (CGPA).

It combines **data science + interactive visualization** to deliver insights in a clean, dashboard-style interface.

This project demonstrates practical skills in:

* Machine Learning model building
* Data visualization
* Model deployment using Streamlit

---

## ✨ Key Features

* 🎯 **Accurate Prediction** – Predict expected placement package instantly
* 📊 **Interactive Dashboard** – Clean and modern UI with KPI metrics
* 📈 **Dynamic Visualization** – CGPA vs Package trend using Plotly
* ⚡ **Real-Time Results** – Instant predictions with smooth UX
* 📉 **Readiness Score** – Visual indicator of placement potential
* 🎨 **Professional UI/UX** – Dashboard-like experience

---

## 🧠 Machine Learning Approach

* Model Type: **Regression Model**
* Input Feature: CGPA
* Output: Predicted Salary (LPA)

### Workflow:

1. Data preprocessing
2. Model training using regression
3. Model evaluation
4. Model serialization using Joblib
5. Deployment using Streamlit

---

## 🛠️ Tech Stack

| Category      | Tools Used   |
| ------------- | ------------ |
| Programming   | Python       |
| ML Library    | Scikit-learn |
| Web Framework | Streamlit    |
| Visualization | Plotly       |
| Data Handling | NumPy        |
| Model Storage | Joblib       |

---

## 📂 Project Structure

```
📁 CGPA-Package-Predictor
│── app.py                      # Streamlit web app
│── regression_model.joblib     # Trained ML model
│── requirements.txt            # Dependencies
│── README.md                   # Documentation
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository

```
git clone https://github.com/your-username/cgpa-package-predictor.git
cd cgpa-package-predictor
```

### 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

### 3️⃣ Run Application

```
streamlit run app.py
```

---

## 📊 How It Works

* User selects CGPA using slider
* Model predicts expected package
* Dashboard displays:

  * 📌 Predicted salary (LPA)
  * 📊 Readiness score
  * 📈 Interactive trend graph

---

## 📈 Output Preview

* 💼 **Predicted Package:** ₹ X.XX LPA
* 📊 **Readiness Score:** XX%
* 📉 **Trend Graph:** CGPA vs Salary

---

## 🚀 Future Improvements

* 🔹 Add features like internships, skills, projects
* 🔹 Improve model with larger datasets
* 🔹 Add salary range (min / max / avg prediction)
* 🔹 Deploy with CI/CD pipeline
* 🔹 Add user login & history tracking

---

## 🌐 Deployment Options

* Streamlit Cloud
* AWS / Azure
* Docker (for production-ready deployment)

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a new branch
3. Make your changes
4. Submit a pull request

---

## 📜 License

This project is licensed under the **MIT License**.

---

## 👩‍💻 Author

**Vaishnavi N H**
*Data Analyst | ML Enthusiast | Power BI Developer*

---

## ⭐ Support

If you found this project helpful:

* Give it a ⭐ on GitHub
* Share it with your network

---

> 💡 *This project is a great addition to Data Science & ML portfolios and demonstrates real-world deployment skills.*
