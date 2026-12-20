import numpy as np
import pandas as pd

from schemas import FEATURE_NAMES, validate_patient

LABELS = {0: "Sem doença cardíaca", 1: "Com doença cardíaca"}


def predict(model, payload):
    patient, errors = validate_patient(payload)
    if errors:
        return None, errors

    # Campos opcionais não informados viram NaN e são imputados pelo pipeline.
    row = pd.DataFrame([[patient.get(name, np.nan) for name in FEATURE_NAMES]],
                       columns=FEATURE_NAMES)
    prediction = int(model.predict(row)[0])
    probability = float(model.predict_proba(row)[0][1])

    return {
        "prediction": prediction,
        "label": LABELS[prediction],
        "probability": round(probability, 4),
    }, {}
