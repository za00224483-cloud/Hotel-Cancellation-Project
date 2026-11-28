# 🏨 Hotel Cancellation Prediction Dashboard

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32.0-FF4B4B)
![Pandas](https://img.shields.io/badge/Pandas-2.2.1-150458)
![SQLite](https://img.shields.io/badge/SQLite-3-003B57)
![Plotly](https://img.shields.io/badge/Plotly-5.19.0-3F4F75)
![Security](https://img.shields.io/badge/Security-Bcrypt-green)

An enterprise-grade, interactive Machine Learning dashboard built using **Python** and **Streamlit**. This application allows users to securely log in, analyze hotel booking data, and predict cancellation risks through a simulated ML model.

## 📖 Project Overview
Hotel booking cancellations are a major challenge for the hospitality industry, causing significant revenue loss. This project provides a professional dashboard that visualizes key booking metrics and allows users to check the probability of a booking being cancelled based on specific input features. 

*Note: At this stage, the prediction module uses simulated logic. Actual Machine Learning model training will be integrated in the final project scope.*

## ✨ Key Features
- **Secure Authentication System:** Complete Signup and Login functionality. Passwords are securely hashed using `bcrypt` before storing them in the database.
- **Database Integration:** SQLite3 is used to securely store user credentials and validate login attempts.
- **Interactive Visualizations:** Dynamic Pie Charts and Histograms built with `Plotly Express` for deep data insights.
- **Premium UI/UX:** Clean, corporate Light Theme with custom CSS for a modern, professional appearance.
- **Simulated Prediction Module:** A robust form that allows users to input parameters (Lead time, Deposit type, Previous cancellations) and receive a risk analysis.

## 🛠️ Tech Stack
- **Frontend & App Framework:** Streamlit
- **Data Manipulation:** Pandas
- **Data Visualization:** Plotly Express
- **Database:** SQLite3 (Built-in Python)
- **Security & Hashing:** Bcrypt

## 📂 Project Structure
```text
Hotel-Cancellation-Project/
│
├── data/                  # Folder for dataset (booking.csv)
├── src/                   # Source code package
│   ├── __init__.py        # Marks directory as a Python package
│   ├── auth.py            # Login/Signup logic & Security
│   ├── dashboard.py       # Dashboard UI, CSS & Charts
│   └── database.py        # SQLite connection & table initialization
│
├── app.py                 # Main entry point of the application
├── requirements.txt       # Project dependencies
├── .gitignore             # Files excluded from GitHub (venv, db, data)
└── README.md              # Project documentation