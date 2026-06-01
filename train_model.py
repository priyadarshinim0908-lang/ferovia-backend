import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib

data = {
    "ph": [6.5, 6.8, 7.0, 6.7, 6.9],
    "temperature": [35, 37, 36, 38, 37],
    "inoculum_pct": [4, 5, 6, 5, 4],
    "incubation_hours": [48, 48, 72, 60, 48],
    "agitation_rpm": [180, 200, 220, 210, 190],
    "dissolved_oxygen": [80, 85, 90, 88, 82],
    "yield_value": [85, 92, 95, 93, 89]
}

df = pd.DataFrame(data)

X = df.drop("yield_value", axis=1)
y = df["yield_value"]

model = RandomForestRegressor(n_estimators=100)

model.fit(X, y)

joblib.dump(model, "yield_model.pkl")

print("Model trained successfully!")