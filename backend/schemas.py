"""Definição e validação dos dados de entrada do paciente.

A validação acontece antes de os dados chegarem ao modelo: tipos, faixas
plausíveis e categorias permitidas. Isso evita predições sobre dados sem
sentido e impede que entradas maliciosas cheguem ao pipeline.
"""
from dataclasses import dataclass
from typing import Optional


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


# A ordem é a mesma usada no treino do modelo (lista FEATURES do notebook).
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


def _to_number(value) -> Optional[float]:
    # bool é subclasse de int em Python; não queremos aceitar true/false como número.
    if isinstance(value, bool):
        return None
    if isinstance(value, (int, float)):
        return float(value)
    if isinstance(value, str):
        try:
            return float(value.strip().replace(",", "."))
        except ValueError:
            return None
    return None


def _validate_field(field, raw_value):
    """Retorna (valor_validado, mensagem_de_erro)."""
    if raw_value is None or raw_value == "":
        if field.required:
            return None, "Campo obrigatório."
        return None, None  # ausente: o pipeline do modelo faz a imputação

    number = _to_number(raw_value)
    if number is None or number != number:  # number != number detecta NaN
        return None, "Deve ser um número."

    if isinstance(field, CategoricalField):
        if not number.is_integer() or int(number) not in field.options:
            allowed = ", ".join(str(k) for k in field.options)
            return None, f"Valor inválido. Opções: {allowed}."
        return int(number), None

    if field.integer and not number.is_integer():
        return None, "Deve ser um número inteiro."
    if not field.min_value <= number <= field.max_value:
        return None, f"Deve estar entre {field.min_value:g} e {field.max_value:g}."
    return number, None


def validate_patient(payload):
    """Valida o JSON recebido e retorna (dados_limpos, erros_por_campo)."""
    if not isinstance(payload, dict):
        return None, {"_body": "O corpo da requisição deve ser um objeto JSON."}

    unknown = set(payload) - set(FEATURE_NAMES)
    errors = {name: "Campo não reconhecido." for name in sorted(unknown)}

    clean = {}
    for field in FIELDS:
        value, error = _validate_field(field, payload.get(field.name))
        if error:
            errors[field.name] = error
        else:
            clean[field.name] = value

    if errors:
        return None, errors
    return clean, {}
