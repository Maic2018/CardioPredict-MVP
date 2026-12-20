"""Configurações centrais da API."""
import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
ML_DIR = os.path.join(BASE_DIR, "ml_model")

# Os caminhos podem ser sobrescritos por variáveis de ambiente. Isso permite,
# por exemplo, rodar o teste de desempenho contra um modelo candidato antes de
# substituir o modelo em produção:  MODEL_PATH=novo_modelo.pkl pytest
MODEL_PATH = os.environ.get("MODEL_PATH", os.path.join(ML_DIR, "heart_disease_model.pkl"))
TEST_DATA_PATH = os.environ.get("TEST_DATA_PATH",
                                os.path.join(ML_DIR, "heart_disease_test.csv"))

TARGET_COLUMN = "target"

# Em produção, restrinja à origem do front-end (ex.: "https://meu-front.com").
CORS_ORIGINS = os.environ.get("CORS_ORIGINS", "*")
