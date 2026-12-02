# 🔥 Forest Fire Weather Index (FWI) Prediction

A machine learning web app that predicts the **Fire Weather Index (FWI)** from weather and fuel-moisture readings. It uses a Ridge Regression model served with Flask and deployed on AWS Elastic Beanstalk.

**Live demo:** _add your Elastic Beanstalk link here (if the environment is running)_

---

## 📌 Overview

The Fire Weather Index is a standard measure of wildfire danger. This project trains a regression model on the **Algerian Forest Fires dataset** and provides a simple web interface where a user enters weather conditions and gets an instant FWI prediction.

## 📊 Dataset

- **Source:** Algerian Forest Fires dataset (UCI Machine Learning Repository)
- **Size:** 243 records from two regions of Algeria: Bejaia (Region 0) and Sidi Bel-abbes (Region 1)
- **Period:** June to September 2012
- **Target:** `FWI` (Fire Weather Index)

## 🧮 Model Inputs

| Feature | Description |
|---|---|
| Temperature | Temperature in °C |
| RH | Relative humidity (%) |
| Ws | Wind speed (km/h) |
| Rain | Rainfall (mm) |
| FFMC | Fine Fuel Moisture Code |
| DMC | Duff Moisture Code |
| ISI | Initial Spread Index |
| Classes | Fire status (0 = Not Fire, 1 = Fire) |
| Region | 0 = Bejaia, 1 = Sidi Bel-abbes |

`DC` and `BUI` were removed during feature selection because they are highly correlated (above 0.85) with other features.

## 🔬 Machine Learning Workflow

1. **Exploratory data analysis and feature engineering:** cleaning, encoding `Classes`, correlation analysis
2. **Feature selection:** removal of highly correlated features
3. **Scaling:** `StandardScaler`
4. **Model training:** Ridge Regression, compared with other linear models
5. **Evaluation:** R² score of about **0.98** on the test set
6. **Serialization:** model and scaler saved with `pickle`

## 🗂️ Project Structure

```
testforestfire/
├── application.py        # Flask app (routes and prediction logic)
├── requirements.txt      # Python dependencies
├── models/
│   ├── ridge.pkl         # Trained Ridge Regression model
│   └── scaler.pkl        # Fitted StandardScaler
├── notebooks/
│   ├── 2.0-EDA And FE Algerian Forest Fires.ipynb
│   ├── 3.0-Model Training.ipynb
│   └── Algerian_forest_fires_cleaned_dataset.csv
├── templates/
│   ├── index.html        # Landing page
│   └── home.html         # Prediction form and result
└── README.md
```

## 🛠️ Tech Stack

- **Language:** Python
- **ML:** scikit-learn, NumPy, pandas
- **Web framework:** Flask
- **Frontend:** HTML and CSS
- **Deployment:** AWS Elastic Beanstalk
- **Development:** GitHub Codespaces

## 🚀 Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/Muhammadyousaf96/testforestfire.git
cd testforestfire

# 2. (Optional) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
python application.py
```

Open `http://127.0.0.1:5000` in your browser and click **Start Prediction**.

### Example input

| Temperature | RH | Ws | Rain | FFMC | DMC | ISI | Classes | Region |
|---|---|---|---|---|---|---|---|---|
| 29 | 57 | 18 | 0.0 | 65.7 | 3.4 | 1.3 | Not Fire | Region 0 |

Expected output: an FWI of about **0.5**.

## ☁️ Deployment (AWS Elastic Beanstalk)

1. Create the deployment package:
   ```bash
   zip -r deploy.zip application.py requirements.txt models templates
   ```
2. In the AWS Console, open **Elastic Beanstalk → Create application**.
3. Choose **Web server environment**, platform **Python**, and upload `deploy.zip`.
4. Select the **Single instance** preset and attach the service role and EC2 instance profile.
5. Wait until the environment health is **Ok**, then open the domain link.

The Flask object is named `application`, which is what Elastic Beanstalk looks for by default.

## ⚠️ Notes

- Use the same scikit-learn version as the one used for training, or the pickled model may fail to load.
- The feature order in `application.py` must match the training order exactly.
- The live link works only while the Elastic Beanstalk environment is running.

## 🔮 Future Improvements

- Add input validation and value-range hints
- Add HTTPS and a custom domain
- Add a fire-risk category (low, medium, high) based on the predicted FWI
- Add automatic deployment with GitHub Actions

## 👤 Author

**Muhammad Yousaf**
GitHub: [@Muhammadyousaf96](https://github.com/Muhammadyousaf96)

## 📄 License

This project is for educational purposes.