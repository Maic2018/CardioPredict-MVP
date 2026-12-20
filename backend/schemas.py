import math
from dataclasses import dataclass


@dataclass(frozen=True)
class NumericField:
    name: str
    description: str
    min_value: float
    max_value: float
    integer: bool = False
    required: bool = True


@dataclass(frozen=True)
class CategoricalField:
    name: str
    description: str
    options: dict
    required: bool = True


# Mesma ordem de atributos usada no treino do modelo.
FIELDS = [
    NumericField("age", "Idade (anos)", 18, 100, integer=True),
    NumericField("trestbps", "Pressão arterial em repouso (mm Hg)", 80, 220, integer=True),
    NumericField("chol", "Colesterol sérico (mg/dl)", 100, 600, integer=True),
    NumericField("thalach", "Frequência cardíaca máxima (bpm)", 60, 220, integer=True),
    NumericField("oldpeak", "Depressão do segmento ST induzida por exercício", 0, 7),
    NumericField("ca", "Nº de vasos principais coloridos por fluoroscopia", 0, 3,
                 integer=True, required=False),
    CategoricalField("cp", "Tipo de dor no peito", {
        1: "Angina típica", 2: "Angina atípica", 3: "Dor não anginosa", 4: "Assintomático"}),
    CategoricalField("restecg", "ECG em repouso", {
        0: "Normal", 1: "Anormalidade de onda ST-T", 2: "Hipertrofia ventricular esquerda"}),
    CategoricalField("slope", "Inclinação do segmento ST no pico do exercício", {
        1: "Ascendente", 2: "Plana", 3: "Descendente"}),
    CategoricalField("thal", "Cintilografia com tálio", {
        3: "Normal", 6: "Defeito fixo", 7: "Defeito reversível"}, required=False),
    CategoricalField("sex", "Sexo", {0: "Feminino", 1: "Masculino"}),
    CategoricalField("fbs", "Glicemia em jejum > 120 mg/dl", {0: "Não", 1: "Sim"}),
    CategoricalField("exang", "Angina induzida por exercício", {0: "Não", 1: "Sim"}),
]

FEATURE_NAMES = [field.name for field in FIELDS]


def _validate_field(field, value):
    if value is None:
        return None, "Campo obrigatório." if field.required else None

    # bool é subclasse de int, então true/false passaria como 1/0.
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        return None, "Deve ser um número."

    if isinstance(field, CategoricalField):
        if value not in field.options:
            allowed = ", ".join(str(k) for k in field.options)
            return None, f"Valor inválido. Opções: {allowed}."
        return int(value), None

    if field.integer and value != int(value):
        return None, "Deve ser um número inteiro."
    if not field.min_value <= value <= field.max_value:
        return None, f"Deve estar entre {field.min_value:g} e {field.max_value:g}."
    return value, None


def validate_patient(payload):
    if not isinstance(payload, dict):
        return None, {"_body": "O corpo da requisição deve ser um objeto JSON."}

    errors = {name: "Campo não reconhecido." for name in payload if name not in FEATURE_NAMES}
    patient = {}
    for field in FIELDS:
        value, error = _validate_field(field, payload.get(field.name))
        if error:
            errors[field.name] = error
        elif value is not None:
            patient[field.name] = value

    if errors:
        return None, errors
    return patient, {}
