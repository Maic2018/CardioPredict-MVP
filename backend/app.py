import logging

from flasgger import Swagger
from flask import Flask
from flask_cors import CORS

import config
from model_loader import load_model
from routes import PATIENT_SCHEMA, register_routes
from services import PredictionService

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)


def create_app(model=None):
    """Cria a aplicação Flask. O modelo pode ser injetado (útil nos testes)."""
    app = Flask(__name__)
    CORS(app, origins=config.CORS_ORIGINS)

    app.config["SWAGGER"] = {
        "title": "API - Predição de Doença Cardíaca",
        "uiversion": 3,
        "specs_route": "/apidocs/",
    }
    Swagger(app, template={
        "info": {
            "title": "API - Predição de Doença Cardíaca",
            "description": "Serve o modelo de machine learning treinado no notebook do MVP. "
                           "Projeto acadêmico: não substitui avaliação médica.",
            "version": "1.0.0",
        },
        "definitions": {"Patient": PATIENT_SCHEMA},
    })

    if model is None:
        model = load_model(config.MODEL_PATH)
        logger.info("Modelo carregado de %s", config.MODEL_PATH)

    register_routes(app, PredictionService(model))
    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000, debug=False)
