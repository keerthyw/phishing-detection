import sys
import joblib
import pandas as pd
from features import extract_features

model = joblib.load("models/phishing_model.joblib")   # load the saved model
url = sys.argv[1]                                     # the URL you type after the command
X = pd.DataFrame([extract_features(url)])             # same features as training
prob = model.predict_proba(X)[0][1]                   # chance it's phishing (0 to 1)

if prob >= 0.5:
    print(f"PHISHING ({prob:.0%} sure)")
else:
    print(f"Legitimate ({1 - prob:.0%} sure)")