"""Testes de integração da API com o modelo real."""
import pytest

from app import create_app

HIGH_RISK_PATIENT = {
    "age": 62, "sex": 1, "cp": 4, "trestbps": 150, "chol": 280, "fbs": 1, "restecg": 2,
    "thalach": 115, "exang": 1, "oldpeak": 2.6, "slope": 2, "ca": 2, "thal": 7,
}
LOW_RISK_PATIENT = {
    "age": 45, "sex": 0, "cp": 3, "trestbps": 120, "chol": 210, "fbs": 0, "restecg": 0,
    "thalach": 170, "exang": 0, "oldpeak": 0.0, "slope": 1, "ca": 0, "thal": 3,
}


@pytest.fixture(scope="module")
def client():
    return create_app().test_client()


def test_predict_high_risk_patient(client):
    response = client.post("/api/predict", json=HIGH_RISK_PATIENT)
    assert response.status_code == 200
    body = response.get_json()
    assert body["prediction"] == 1
    assert body["label"] == "Com doença cardíaca"
    assert body["probability"] > 0.5


def test_predict_low_risk_patient(client):
    response = client.post("/api/predict", json=LOW_RISK_PATIENT)
    assert response.status_code == 200
    body = response.get_json()
    assert body["prediction"] == 0
    assert body["probability"] < 0.5


def test_optional_fields_can_be_omitted(client):
    patient = {k: v for k, v in HIGH_RISK_PATIENT.items() if k not in ("ca", "thal")}
    response = client.post("/api/predict", json=patient)
    assert response.status_code == 200
    assert response.get_json()["prediction"] in (0, 1)


def test_missing_required_field_returns_400(client):
    patient = {k: v for k, v in LOW_RISK_PATIENT.items() if k != "age"}
    response = client.post("/api/predict", json=patient)
    assert response.status_code == 400
    assert "age" in response.get_json()["errors"]


@pytest.mark.parametrize("field, value", [
    ("age", 150),          # fora da faixa
    ("cp", 5),             # categoria inexistente
    ("chol", "abc"),       # não numérico
    ("sex", True),         # booleano não é aceito como número
    ("oldpeak", -1),       # negativo
])
def test_invalid_values_return_400(client, field, value):
    response = client.post("/api/predict", json={**LOW_RISK_PATIENT, field: value})
    assert response.status_code == 400
    assert field in response.get_json()["errors"]


def test_unknown_field_is_rejected(client):
    response = client.post("/api/predict", json={**LOW_RISK_PATIENT, "cpf": "123"})
    assert response.status_code == 400
    assert "cpf" in response.get_json()["errors"]


def test_non_json_body_returns_400(client):
    response = client.post("/api/predict", data="texto", content_type="text/plain")
    assert response.status_code == 400


def test_model_info(client):
    response = client.get("/api/model")
    assert response.status_code == 200
    assert len(response.get_json()["features"]) == 13
