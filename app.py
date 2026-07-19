from flask import Flask, render_template, request
import pandas as pd
import pickle

app = Flask(__name__)

# ---------------- LOAD MODEL ---------------- #

with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("encoders.pkl", "rb") as f:
    encoders = pickle.load(f)

# ---------------- LOAD DATASET ---------------- #

df = pd.read_csv("dataset.csv")

cities = sorted(df["City"].dropna().unique())
cuisines = sorted(df["Cuisines"].dropna().unique())

# ---------------- HOME ---------------- #

@app.route("/")
def home():
    return render_template("login.html")


# ---------------- LOGIN ---------------- #

@app.route("/login", methods=["POST"])
def login():

    username = request.form["username"]
    password = request.form["password"]

    if password == username + "@123":

        return render_template(
            "dashboard.html",
            cities=cities,
            cuisines=cuisines
        )

    return render_template(
        "login.html",
        error="Invalid Username or Password"
    )


# ---------------- PREDICT ---------------- #

@app.route("/predict", methods=["POST"])
def predict():

    try:

        country = int(request.form["country"])

        city = request.form["city"]

        cuisine = request.form["cuisine"]

        cost = int(request.form["cost"])

        booking = request.form["booking"]

        delivery = request.form["delivery"]

        delivering = request.form["delivering"]

        price = int(request.form["price"])

        votes = int(request.form["votes"])

        city = encoders["City"].transform([city])[0]

        cuisine = encoders["Cuisines"].transform([cuisine])[0]

        booking = encoders["Has Table booking"].transform([booking])[0]

        delivery = encoders["Has Online delivery"].transform([delivery])[0]

        delivering = encoders["Is delivering now"].transform([delivering])[0]

        data = pd.DataFrame([[
            country,
            city,
            cuisine,
            cost,
            booking,
            delivery,
            delivering,
            price,
            votes
        ]], columns=[
            "Country Code",
            "City",
            "Cuisines",
            "Average Cost for two",
            "Has Table booking",
            "Has Online delivery",
            "Is delivering now",
            "Price range",
            "Votes"
        ])

        prediction = model.predict(data)[0]

        return render_template(
            "dashboard.html",
            prediction=round(prediction,2),
            cities=cities,
            cuisines=cuisines
        )

    except Exception as e:

        return render_template(
            "dashboard.html",
            prediction="Error : " + str(e),
            cities=cities,
            cuisines=cuisines
        )


if __name__ == "__main__":
    app.run(debug=True)