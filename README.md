# 🍽️ Restaurant Rating Prediction Using Machine Learning

## 📌 Project Overview

Restaurant Rating Prediction is a Machine Learning web application that predicts the aggregate rating of a restaurant based on various features such as country, city, cuisine, average cost, online delivery, table booking, price range, and customer votes.

The application is built using **Python**, **Flask**, **Scikit-learn**, **HTML**, **CSS**, and **JavaScript**. A trained Decision Tree Regression model is integrated into a simple web interface, allowing users to log in and predict restaurant ratings without requiring a database.

---

## 🎯 Objective

* Predict restaurant ratings using Machine Learning.
* Build a simple web-based application using Flask.
* Integrate a trained ML model into a user-friendly interface.
* Demonstrate the complete Machine Learning workflow from data preprocessing to deployment.

---

## ✨ Features

* 🔐 Simple Login Authentication
* 🤖 Machine Learning-Based Rating Prediction
* 📊 Decision Tree Regression Model
* 📝 Dynamic Prediction Form
* 🎨 Responsive User Interface
* ⚡ Fast Predictions
* 💾 No Database Required
* 🌐 Deployment Ready

---

## 🛠️ Technologies Used

### Frontend

* HTML5
* CSS3
* JavaScript

### Backend

* Python
* Flask

### Machine Learning

* Scikit-learn
* Pandas
* NumPy

### Model Storage

* Pickle (.pkl)

### Deployment

* Render

---

## 📂 Project Structure

```text
Restaurant-Rating-Prediction/
│
├── app.py
├── train_model.py
├── dataset.csv
├── model.pkl
├── encoders.pkl
├── requirements.txt
├── README.md
│
├── templates/
│   ├── login.html
│   └── dashboard.html
│
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js
```

---

## 📊 Dataset

The project uses the **Zomato Restaurant Dataset**, which contains restaurant information such as:

* Country Code
* City
* Cuisines
* Average Cost for Two
* Has Table Booking
* Has Online Delivery
* Is Delivering Now
* Price Range
* Votes
* Aggregate Rating (Target Variable)

---

## ⚙️ Machine Learning Workflow

1. Load the dataset
2. Handle missing values
3. Encode categorical variables
4. Split data into training and testing sets
5. Train the Decision Tree Regression model
6. Evaluate the model
7. Save the trained model using Pickle
8. Load the model in the Flask application
9. Predict restaurant ratings from user input

---

## 🚀 Installation

Clone the repository:

```bash
git clone https://github.com/GURUZ-ANTONY-MERSON-S/Restaurant-Rating-Prediction.git
```

Navigate to the project folder:

```bash
cd Restaurant-Rating-Prediction
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Train the model:

```bash
python train_model.py
```

Run the application:

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000/
```

---

## 🔑 Login Credentials

The application uses a simple authentication rule:

* **Username:** Any username
* **Password:** `Username@123`

### Example

| Username | Password  |
| -------- | --------- |
| ABCD     | ABCD@123  |
| Admin    | Admin@123 |
| User     | User@123  |

---

## 📈 Model

* Algorithm: Decision Tree Regressor
* Target Variable: Aggregate Rating
* Model Storage: `model.pkl`

---

## 📷 Application Workflow

1. User opens the application.
2. User logs in using the username and password rule.
3. Dashboard is displayed.
4. User enters restaurant details.
5. Flask processes the input.
6. The trained model predicts the restaurant rating.
7. Predicted rating is displayed on the dashboard.

---

## 🔮 Future Enhancements

* Random Forest Regression for improved accuracy
* Feature Importance Visualization
* Model Performance Dashboard
* Prediction History
* User Registration
* Cloud Deployment
* Interactive Data Visualizations

---

## 👨‍💻 Author

**GURUZ ANTONY MERSON S**

Bachelor of Engineering – Computer Science and Engineering (IoT)

KSR College of Engineering

---

## 📄 License

This project is developed for educational and learning purposes.
