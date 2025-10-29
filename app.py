from flask import Flask, render_template, request, redirect, url_for, session
from flask_sqlalchemy import SQLAlchemy
import pandas as pd
import numpy as np
import pickle
from sklearn.linear_model import LinearRegression

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

# Set up the database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define the User model
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(150), nullable=False)

# Define the Prediction model
class Prediction(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    hour = db.Column(db.Integer, nullable=False)
    day_type = db.Column(db.Integer, nullable=False)
    weather = db.Column(db.Integer, nullable=False)
    lag1 = db.Column(db.Float, nullable=False)
    prediction = db.Column(db.Float, nullable=False)
    username = db.Column(db.String(150), db.ForeignKey('user.username'), nullable=False)

# Initialize the machine learning model (example with LinearRegression)
model = LinearRegression()
# Load your trained model (if you have one)
# model = pickle.load(open('traffic_predictor_model.pkl', 'rb'))

# Homepage (login and registration)
@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        action = request.form.get('action')
        username = request.form.get('username')
        password = request.form.get('password')

        if action == 'login':
            user = User.query.filter_by(username=username).first()
            if user and user.password == password:
                session['username'] = username
                return redirect(url_for('dashboard'))
            else:
                return render_template('index.html', error="Invalid credentials")

        elif action == 'register':
            existing_user = User.query.filter_by(username=username).first()
            if existing_user:
                return render_template('index.html', error="Username already exists")
            new_user = User(username=username, password=password)
            db.session.add(new_user)
            db.session.commit()
            session['username'] = username
            return redirect(url_for('dashboard'))

    return render_template('index.html')

# Prediction page
@app.route('/predict', methods=['POST'])
def predict():
    if 'username' not in session:
        return redirect(url_for('index'))

    hour = int(request.form['hour'])
    day_type = int(request.form['day_type'])
    weather = int(request.form['weather'])
    lag1 = float(request.form['lag1'])

    # Prepare the input data for prediction
    input_data = np.array([[hour, day_type, weather, lag1]])

    # Make the prediction (assuming you've trained a model)
    prediction = model.predict(input_data)[0]

    # Save the prediction to the database
    new_prediction = Prediction(hour=hour, day_type=day_type, weather=weather, lag1=lag1, prediction=prediction, username=session['username'])
    db.session.add(new_prediction)
    db.session.commit()

    return render_template('index.html', prediction=prediction)

# Dashboard page to view recent predictions
@app.route('/dashboard')
def dashboard():
    if 'username' not in session:
        return redirect(url_for('index'))

    # Fetch recent predictions for the logged-in user
    predictions = Prediction.query.filter_by(username=session['username']).order_by(Prediction.id.desc()).limit(5).all()

    return render_template('dashboard.html', predictions=predictions)

# Logout route
@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Create the database and tables if they don't exist
    db.create_all()
    app.run(debug=True)
