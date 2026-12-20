from flask import jsonify, redirect, request

PATIENT_SCHEMA = {
    "type": "object",
    "required": ["age", "sex", "cp", "trestbps", "chol", "fbs", "restecg",
                 "thalach", "exang", "oldpeak", "slope"],
    "properties": {
        "age": {"type": "integer", "example": 62, "description": "Idade (18-100)"},
        "sex": {"type": "integer", "enum": [0, 1], "example": 1,
                "description": "0 = feminino, 1 = masculino"},
        "cp": {"type": "integer", "enum": [1, 2, 3, 4], "example": 4,
               "description": "Dor no peito: 1 = angina típica, 2 = atípica, "
                              "3 = não anginosa, 4 = assintomático"},
        "trestbps": {"type": "integer", "example": 150,
                     "description": "Pressão em repouso, mm Hg (80-220)"},
        "chol": {"type": "integer", "example": 280, "description": "Colesterol, mg/dl (100-600)"},
        "fbs": {"type": "integer", "enum": [0, 1], "example": 1,
                "description": "Glicemia em jejum > 120 mg/dl"},
        "restecg": {"type": "integer", "enum": [0, 1, 2], "example": 2,
                    "description": "ECG: 0 = normal, 1 = ST-T, 2 = hipertrofia VE"},
        "thalach": {"type": "integer", "example": 115,
                    "description": "Frequência cardíaca máxima (60-220)"},
        "exang": {"type": "integer", "enum": [0, 1], "example": 1,
                  "description": "Angina induzida por exercício"},
        "oldpeak": {"type": "number", "example": 2.6,
                    "description": "Depressão do segmento ST (0-7)"},
        "slope": {"type": "integer", "enum": [1, 2, 3], "example": 2,
                  "description": "Inclinação ST: 1 = ascendente, 2 = plana, 3 = descendente"},
        "ca": {"type": "integer", "enum": [0, 1, 2, 3], "example": 2,
               "description": "Vasos coloridos por fluoroscopia (opcional)"},
        "thal": {"type": "integer", "enum": [3, 6, 7], "example": 7,
                 "description": "Tálio: 3 = normal, 6 = defeito fixo, "
                                "7 = defeito reversível (opcional)"},
    },
}


def register_routes(app, prediction_service):
    @app.route("/")
    def index():
        return redirect("/apidocs/")

    @app.route("/api/health", methods=["GET"])
    def health():
        """
        Verifica se a API está no ar.
        ---
        tags:
          - Sistema
        responses:
          200:
            description: API funcionando
        """
        return jsonify({"status": "ok"}), 200

    @app.route("/api/model", methods=["GET"])
    def model_info():
        """
        Informações sobre o modelo de machine learning carregado.
        ---
        tags:
          - Modelo
        responses:
          200:
            description: Tipo do modelo, atributos de entrada e classes de saída
        """
        return jsonify(prediction_service.model_info()), 200

    @app.route("/api/predict", methods=["POST"])
    def predict():
        """
        Prediz se um paciente tem doença cardíaca.
        Os dados enviados são usados apenas em memória e não são armazenados.
        ---
        tags:
          - Modelo
        parameters:
          - in: body
            name: body
            required: true
            schema:
              $ref: '#/definitions/Patient'
        responses:
          200:
            description: Predição realizada
            schema:
              type: object
              properties:
                prediction:
                  type: integer
                  example: 1
                label:
                  type: string
                  example: Com doença cardíaca
                probability:
                  type: number
                  example: 0.9531
          400:
            description: Dados inválidos (detalhe por campo em "errors")
        """
        payload = request.get_json(silent=True)
        result, errors = prediction_service.predict(payload)
        if errors:
            return jsonify({"message": "Dados inválidos.", "errors": errors}), 400
        return jsonify(result), 200
