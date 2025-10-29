# README -- Flask Machine Learning Prediction Web App

## Project Title:

**Traffic Flow Prediction Web Application using Flask**

------------------------------------------------------------------------

### 📘 Overview

This project is a **Flask-based web application** that allows users to
**register, log in, and make machine learning predictions** (for
example, traffic flow prediction). The app integrates **user
authentication**, **SQLite database**, and **machine learning (Linear
Regression)** to demonstrate a complete data-driven web system.

------------------------------------------------------------------------

### ⚙️ Features

-   🔐 **User Authentication:** Register, log in, and manage user
    sessions securely.
-   🧠 **Machine Learning Model:** Uses a trained Linear Regression
    model for predictions.
-   🧾 **Database Integration:** SQLite database to store user data and
    prediction history.
-   📊 **Dashboard:** Displays the user's recent predictions.
-   🌐 **Flask Framework:** Simple, lightweight Python web framework.

------------------------------------------------------------------------

### 🧩 Technologies Used

  Component       Technology
  --------------- ----------------------------------
  Backend         Python, Flask
  Database        SQLite
  Frontend        HTML, CSS (Jinja Templates)
  ML Model        scikit-learn (Linear Regression)
  Data Handling   NumPy, Pandas

------------------------------------------------------------------------

### 📂 Project Structure

    📁 Flask-ML-Prediction-App
    │
    ├── app.py                # Main Flask application file
    ├── users.db              # SQLite database file (auto-created)
    ├── templates/            # HTML files (index.html, dashboard.html)
    │   ├── index.html
    │   └── dashboard.html
    ├── static/               # (Optional) For CSS/JS files
    ├── traffic_predictor_model.pkl  # (Optional) Trained ML model file
    ├── requirements.txt      # Required dependencies
    └── README.md             # Project documentation

------------------------------------------------------------------------

### 🚀 How to Run the Project

#### 1️⃣ Install Dependencies

``` bash
pip install flask flask_sqlalchemy pandas numpy scikit-learn
```

#### 2️⃣ Run the Application

``` bash
python app.py
```

Then open your browser and visit:

    http://127.0.0.1:5000/

#### 3️⃣ Create an Account

Register a new account or log in with existing credentials.\
After logging in, you'll be redirected to your **dashboard**.

#### 4️⃣ Make Predictions

Enter: - Hour - Day Type - Weather - Lag1 (Previous Value)

Click **Predict** to view your prediction and save it to your history.

------------------------------------------------------------------------

### 🗃️ Database Models

**User Table** \| Field \| Type \| \|--------\|------\| \| id \| Integer
(Primary Key) \| \| username \| String \| \| password \| String \|

**Prediction Table** \| Field \| Type \| \|--------\|------\| \| id \|
Integer (Primary Key) \| \| hour \| Integer \| \| day_type \| Integer \|
\| weather \| Integer \| \| lag1 \| Float \| \| prediction \| Float \|
\| username \| ForeignKey(User.username) \|

------------------------------------------------------------------------

### 📈 Machine Learning Model

Uses **Linear Regression** from scikit-learn.\
To load your trained model, save it as `traffic_predictor_model.pkl` and
update the line:

``` python
model = pickle.load(open('traffic_predictor_model.pkl', 'rb'))
```

------------------------------------------------------------------------

### 🧑‍💻 Author

**Name:** Rubeshkanna Ravichandran\
**Degree:** MCA\
**Domain:** Data Analytics / Machine Learning\
**GitHub:** *(Add your GitHub link here)*

------------------------------------------------------------------------

### 📄 License

This project is licensed under the **MIT License** 
