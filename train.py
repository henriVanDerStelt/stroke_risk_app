import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import joblib

df = pd.read_csv("healthcare-dataset-stroke-data.csv")
df['gender'] = df['gender'].map({'Male': 1, 'Female': 0, 'Other': 0})
df['smoking_status'] = df['smoking_status'].map({'formerly smoked': 1, 'never smoked': 0, 'smokes': 1})