import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score
import joblib

from ml.preprocessing import preprocess
from ml.feature_engineering import feature_engineer

df = pd.read_csv("data/raw/telco_churn.csv")

df = feature_engineer(df)
df = preprocess(df)

X = df.drop("Churn", axis=1)
y = df["Churn"].apply(lambda x: 1 if x == "Yes" else 0)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestClassifier()
model.fit(X_train, y_train)

pred = model.predict(X_test)

print(classification_report(y_test, pred))
print("ROC-AUC:", roc_auc_score(y_test, pred))

joblib.dump(model, "models/churn_model.pkl")