"""Teste de desempenho do modelo de machine learning.

Garante que o modelo carregado pela aplicação atende aos requisitos mínimos
de desempenho no conjunto de teste (holdout) exportado pelo notebook. Esses
pacientes não foram usados no treino nem na escolha do modelo.

Ao substituir o modelo, rode este teste antes da implantação. Se alguma
métrica ficar abaixo do limite, o teste falha e o modelo não deve subir:

    MODEL_PATH=caminho/do/modelo_candidato.pkl pytest
"""
import pandas as pd
import pytest
from sklearn.metrics import accuracy_score, f1_score, recall_score, roc_auc_score

import config
from model_loader import load_model
from schemas import FEATURE_NAMES

# Requisitos de desempenho (justificativa na seção 12 do notebook).
# O recall tem o limite mais alto: em triagem de doença cardíaca, um falso
# negativo (doente classificado como saudável) é o erro mais grave.
THRESHOLDS = {
    "accuracy": 0.80,
    "recall": 0.85,
    "f1": 0.80,
    "roc_auc": 0.85,
}


@pytest.fixture(scope="module")
def model():
    return load_model(config.MODEL_PATH)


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
        "O modelo não atende aos requisitos de desempenho e não deve ser implantado."
    )


def test_probabilities_are_valid(model, test_data):
    X_test, _ = test_data
    proba = model.predict_proba(X_test)
    assert proba.shape == (len(X_test), 2)
    assert ((proba >= 0) & (proba <= 1)).all()
