from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

# Load vectorizer
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))


@app.route("/", methods=["GET", "POST"])

def home():

    prediction = ""

    if request.method == "POST":

        email = request.form["email"]

        # Convert email into vectors
        email_vectorized = vectorizer.transform([email])

        # Predict
        result = model.predict(email_vectorized)

        # Show result
        if result[0] == "Phishing Email":
            prediction = "⚠ PHISHING EMAIL DETECTED"

        else:
            prediction = "✅ SAFE EMAIL"

    return render_template(
        "index.html",
        prediction=prediction
    )


if __name__ == "__main__":
    app.run(debug=True)