
from flask import Flask, request, jsonify, render_template
import joblib
import pandas as pd

app = Flask(__name__)

# Load trained machine learning files
model = joblib.load("heart_model.pkl")
scaler = joblib.load("heart_scaler.pkl")
feature_columns = joblib.load("feature_columns.pkl")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Heart disease prediction
@app.route("/predict", methods=["POST"])
def predict():

    try:
        patient_data = request.get_json()

        if not patient_data:
            return jsonify({
                "error": "No patient data received"
            }), 400

        # Check missing features
        missing = [
            col for col in feature_columns
            if col not in patient_data
        ]

        if missing:
            return jsonify({
                "error": "Missing patient details",
                "missing": missing
            }), 400

        # Arrange patient details in correct order
        patient_df = pd.DataFrame(
            [[float(patient_data[col]) for col in feature_columns]],
            columns=feature_columns
        )

        # Scale patient data
        scaled_data = scaler.transform(patient_df)

        # Predict result
        prediction = int(model.predict(scaled_data)[0])

        # Calculate probability
        probabilities = model.predict_proba(scaled_data)[0]

        risk_index = list(model.classes_).index(1)

        risk_percentage = float(
            probabilities[risk_index] * 100
        )

        # Prepare response
        if prediction == 1:
            message = "Higher predicted risk"
        else:
            message = "Lower predicted risk"

        return jsonify({
            "prediction": prediction,
            "risk_percentage": round(risk_percentage, 2),
            "message": message
        })

    except (ValueError, TypeError) as e:

        return jsonify({
            "error": str(e)
        }), 400

    except Exception as e:

        return jsonify({
            "error": str(e)
        }), 500


# Run Flask application
if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)