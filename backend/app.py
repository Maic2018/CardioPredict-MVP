import logging

import joblib
from flasgger import Swagger
from flask import Flask, jsonify, redirect, request
from flask_cors import CORS

import config
from schemas import FIELDS, CategoricalField
from services import predict

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger(__name__)

EXAMPLE_PATIENT = {
    "age": 62, "sex": 1, "cp": 4, "trestbps": 150, "chol": 280, "fbs": 1, "restecg": 2,
    "thalach": 115, "exang": 1, "oldpeak": 2.6, "slope": 2, "ca": 2, "thal": 7,
}


def patient_schema():
    properties = {}
    for field in FIELDS:
        if isinstance(field, CategoricalField):
            options = ", ".join(f"{key} = {label}" for key, label in field.options.items())
            properties[field.name] = {"type": "integer", "enum": list(field.options),
                                      "description": f"{field.description}: {options}"}
        else:
            properties[field.name] = {
                "type": "integer" if field.integer else "number",
                "description": f"{field.description} "
                               f"({field.min_value:g} a {field.max_value:g})"}
    return {
        "type": "object",
        "required": [field.name for field in FIELDS if field.required],
        "properties": properties,
        "example": EXAMPLE_PATIENT,
    }


def create_app():
    app = Flask(__name__)
    CORS(app, origins=config.CORS_ORIGINS)
    app.config["SWAGGER"] = {"title": "API - Predição de Doença Cardíaca", "uiversion": 3}
    Swagger(app, template={"definitions": {"Patient": patient_schema()}})

    # Carregar um pickle executa código: só use modelos gerados pelo notebook do projeto.
    model = joblib.load(config.MODEL_PATH)
    logger.info("Modelo carregado de %s", config.MODEL_PATH)

    @app.route("/")
    def index():
        return redirect("/apidocs/")

    @app.route("/api/health")
    def health():
        """
        Verifica se a API está no ar.
        ---
        tags: [Sistema]
        responses:
          200:
            description: API funcionando
        """
        return jsonify({"status": "ok"})

    @app.route("/api/predict", methods=["POST"])
    def predict_route():
        """
        Prediz se um paciente tem doença cardíaca. Os dados não são armazenados.
        ---
        tags: [Modelo]
        parameters:
          - in: body
            name: body
            required: true
            schema:
              $ref: '#/definitions/Patient'
        responses:
          200:
            description: Classe prevista (0 ou 1), rótulo e probabilidade de doença
          400:
            description: Dados inválidos, com o erro de cada campo em "errors"
        """
        result, errors = predict(model, request.get_json(silent=True))
        if errors:
            return jsonify({"message": "Dados inválidos.", "errors": errors}), 400
        return jsonify(result)

    return app


if __name__ == "__main__":
    create_app().run(host="0.0.0.0", port=5000)
