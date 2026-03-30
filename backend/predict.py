import joblib
import pandas as pd

model = joblib.load("models/churn_model.pkl")

def predict_churn(data):
    df = pd.DataFrame([data])
    pred = model.predict(df)[0]
    prob = model.predict_proba(df)[0][1]

    explanation = "High risk due to contract type, tenure, charges."
    suggestion = "Offer discount, upgrade plan, assign retention agent."

    return {
        "churn": int(pred),
        "probability": float(prob),
        "reason": explanation,
        "action": suggestion
    }