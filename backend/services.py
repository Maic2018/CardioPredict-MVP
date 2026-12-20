"""Regras de negócio: transformar os dados do paciente em uma predição."""
import numpy as np
import pandas as pd

from schemas import FEATURE_NAMES, validate_patient

LABELS = {0: "Sem doença cardíaca", 1: "Com doença cardíaca"}


class PredictionService:
    def __init__(self, model):
        self._model = model

    def predict(self, payload):
        """Retorna (resultado, erros). Os dados do paciente não são armazenados."""
        patient, errors = validate_patient(payload)
        if errors:
            return None, errors

        # Campos opcionais ausentes viram NaN e são imputados pelo pipeline.
        row = {name: (np.nan if patient.get(name) is None else patient[name])
               for name in FEATURE_NAMES}
        features = pd.DataFrame([row], columns=FEATURE_NAMES)

        prediction = int(self._model.predict(features)[0])
        probability = float(self._model.predict_proba(features)[0][1])

        return {
            "prediction": prediction,
            "label": LABELS[prediction],
            "probability": round(probability, 4),
        }, {}

    def model_info(self):
        model = self._model
        # O modelo final pode estar envolvido em um CalibratedClassifierCV.
        pipeline = getattr(model, "estimator", model)
        steps = getattr(pipeline, "named_steps", {})
        classifier = steps.get("clf", pipeline)
        return {
            "model_type": type(model).__name__,
            "classifier": type(classifier).__name__,
            "features": FEATURE_NAMES,
            "classes": LABELS,
        }
