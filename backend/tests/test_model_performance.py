"""Bloqueia a implantação de um modelo que não atinja o desempenho mínimo.

Para validar um modelo candidato: MODEL_PATH=caminho/do/modelo.pkl pytest
"""
import joblib
import pandas as pd
import pytest
from sklearn.metrics import accuracy_score, f1_score, recall_score, roc_auc_score

import config
from schemas import FEATURE_NAMES

# O recall tem o limite mais alto porque, numa triagem, deixar um doente
# passar como saudável é o erro mais grave.
THRESHOLDS = {
    "accuracy": 0.80,
    "recall": 0.85,
    "f1": 0.80,
    "roc_auc": 0.85,
}


@pytest.fixture(scope="module")
def model():
    return joblib.load(config.MODEL_PATH)


@pytest.fixture(scope="module")
def test_data():
    data = pd.read_csv(config.TEST_DATA_PATH)
    return data[FEATURE_NAMES], data[config.TARGET_COLUMN]


@pytest.fixture(scope="module")
def metrics(model, test_data):
    X_test, y_test = test_data
    y_pred = model.predict(X_test)
    y_proba = model.predict_proba(X_test)[:, 1]
    return {
        "accuracy": accuracy_score(y_test, y_pred),
        "recall": recall_score(y_test, y_pred),
        "f1": f1_score(y_test, y_pred),
        "roc_auc": roc_auc_score(y_test, y_proba),
    }


def test_test_data_has_both_classes(test_data):
    _, y_test = test_data
    assert set(y_test.unique()) == {0, 1}


@pytest.mark.parametrize("metric", THRESHOLDS)
def test_model_meets_performance_threshold(metrics, metric):
    value, minimum = metrics[metric], THRESHOLDS[metric]
    assert value >= minimum, (
        f"{metric} = {value:.3f} está abaixo do mínimo exigido ({minimum:.2f}). "
        "O modelo não deve ser implantado."
    )
