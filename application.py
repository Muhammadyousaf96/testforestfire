import pickle
from flask import Flask, request, render_template

application = Flask(__name__)
app = application

ridge_model = pickle.load(open("models/ridge.pkl", "rb"))
scaler = pickle.load(open("models/scaler.pkl", "rb"))

FEATURES = ["Temperature", "RH", "Ws", "Rain", "FFMC",
            "DMC", "ISI", "Classes", "Region"]

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/predict", methods=["GET", "POST"])
def predict():
    if request.method == "POST":
        values = [float(request.form[k]) for k in FEATURES]
        scaled = scaler.transform([values])
        result = ridge_model.predict(scaled)[0]
        return render_template("home.html", result=round(result, 2))
    return render_template("home.html")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)