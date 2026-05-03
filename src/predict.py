import joblib
import pandas as pd
import os
from src.features import add_features
import sys
import os

sys.path.append(os.path.abspath("../"))

pipeline = joblib.load("model/titanic_pipeline.pkl")



def predict_survival(data: dict):
    try:
        df = pd.DataFrame([data])

        pred = pipeline.predict(df)[0]
        prob = pipeline.predict_proba(df)[0][1]

        return pred, prob

    except Exception as e:
        print("\n❌ REAL ERROR OCCURRED:")
        print(e)
        print("======================\n")

        return None, str(e)