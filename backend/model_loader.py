"""Carga do modelo de machine learning exportado pelo notebook."""
import os

import joblib


class ModelLoadError(RuntimeError):
    """Erro ao localizar ou carregar o arquivo do modelo."""


def load_model(path):
    """Carrega o pipeline (pré-processamento + classificador) salvo com joblib.

    Atenção: desserializar um pickle executa código. Só carregue arquivos
    de origem confiável (gerados pelo próprio notebook do projeto).
    """
    if not os.path.isfile(path):
        raise ModelLoadError(f"Arquivo do modelo não encontrado: {path}")

    model = joblib.load(path)
    if not hasattr(model, "predict") or not hasattr(model, "predict_proba"):
        raise ModelLoadError("O arquivo carregado não é um classificador com predict_proba.")
    return model
