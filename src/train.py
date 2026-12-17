import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score

# 1. Load the dataset you built
data = pd.read_csv("data/urldata.csv")

# 2. X = features, y = answer
X = data.drop(columns=["URL", "Label"])
y = data["Label"]

# 3. 80% to learn from, 20% to test on
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("Training rows:", len(X_train), " Testing rows:", len(X_test))

# 4. A dictionary of models: name -> model
models = {
    "Decision Tree": DecisionTreeClassifier(max_depth=10, random_state=42),
    "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Neural Network (MLP)": MLPClassifier(hidden_layer_sizes=(64, 32), max_iter=500, random_state=42),
    "XGBoost": XGBClassifier(n_estimators=200, learning_rate=0.1),
}

best_name, best_acc = None, 0
for name, model in models.items():
    model.fit(X_train, y_train)
    acc = accuracy_score(y_test, model.predict(X_test))
    print(name, "accuracy:", round(acc, 3))
    if acc > best_acc:              # new champion?
        best_name, best_acc = name, acc

joblib.dump(models[best_name], "models/phishing_model.joblib")
print("Saved best model:", best_name)