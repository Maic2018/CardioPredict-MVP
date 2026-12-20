import os

ML_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ml_model")

# MODEL_PATH pode apontar para um modelo candidato: MODEL_PATH=novo_modelo.pkl pytest
MODEL_PATH = os.environ.get("MODEL_PATH", os.path.join(ML_DIR, "heart_disease_model.pkl"))
TEST_DATA_PATH = os.environ.get("TEST_DATA_PATH", os.path.join(ML_DIR, "heart_disease_test.csv"))
TARGET_COLUMN = "target"

CORS_ORIGINS = os.environ.get("CORS_ORIGINS", "*")
