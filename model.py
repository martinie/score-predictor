import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler


df = pd.read_csv("Student_Performance.csv")
df.columns = df.columns.str.replace('\ufeff', '').str.strip()
df = df.iloc[:, :-1]
df["extra_Curr"] = df["extra_Curr"].map({"Yes": 1, "No": 0})


X = df[["hrs_Studied", "prev_score", "sleep", "sample_practiced", "extra_Curr"]]
y = df["Result"]

# Split data into training and testing sets (80% train, 20% test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Linear Regression Model
model = LinearRegression()
model.fit(X_train, y_train)

# Save model to a .pkl file
with open("model.pkl", "wb") as file:
    pickle.dump(model, file)

print("Model trained and saved as model.pkl!")

