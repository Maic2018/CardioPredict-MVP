# CardioPredict – Predição de Doença Cardíaca

MVP da sprint **Engenharia de Sistemas de Software Inteligentes** (PUC-Rio).

Um modelo de classificação treinado no dataset **Heart Disease – Cleveland** (UCI) estima se
um paciente tem doença cardíaca a partir de 13 dados clínicos. O modelo é servido por uma
API Flask e consumido por um front-end React.

Projeto acadêmico: o resultado não substitui avaliação médica.

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Maic2018/CardioPredict-MVP/blob/main/notebook/MVP_Doenca_Cardiaca.ipynb)

**Vídeo de apresentação:** [https://www.youtube.com/watch?v=C-_MWtzYjRo](https://www.youtube.com/watch?v=C-_MWtzYjRo)

```
├── notebook/    Notebook do Colab: análise, treino, avaliação e exportação do modelo
├── data/        Cópia do dataset
├── backend/     API Flask, modelo exportado (ml_model/) e testes PyTest (tests/)
└── frontend/    Interface React
```

## Modelo

- 303 pacientes, 13 atributos, alvo binário (com ou sem doença), ~46% positivos.
- Holdout estratificado 80/20, pipelines com imputação, one-hot encoding e
  padronização/normalização.
- KNN, Árvore de Classificação, Naive Bayes e SVM comparados com validação cruzada de 10 folds
  e otimizados com `GridSearchCV`.
- Modelo escolhido: SVM (kernel RBF, `C=1`, `gamma=0.01`) com dados padronizados e
  probabilidades calibradas.

| Métrica no conjunto de teste | Valor | Mínimo exigido no teste |
|---|---|---|
| Acurácia | 0,885 | 0,80 |
| Recall | 0,929 | 0,85 |
| F1 | 0,881 | 0,80 |
| ROC AUC | 0,960 | 0,85 |

## Como executar

Requer Python 3.11+ e Node.js 20+.

**Back-end** (`http://localhost:5000`, documentação em `/apidocs`):

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python app.py
```

**Front-end** (`http://localhost:5173`), em outro terminal:

```bash
cd frontend
npm install
npm run dev
```

Os botões **Exemplo: baixo risco** e **Exemplo: alto risco** preenchem o formulário.

Exemplo de chamada direta à API:

```bash
curl -X POST http://localhost:5000/api/predict -H "Content-Type: application/json" \
  -d '{"age":62,"sex":1,"cp":4,"trestbps":150,"chol":280,"fbs":1,"restecg":2,"thalach":115,"exang":1,"oldpeak":2.6,"slope":2,"ca":2,"thal":7}'
# {"label": "Com doença cardíaca", "prediction": 1, "probability": 0.9916}
```

Também é possível subir tudo com `docker compose up --build` (front-end na porta 8080).
O build do back-end roda os testes e falha se o modelo não atingir o desempenho mínimo.

## Testes

```bash
cd backend
pytest -v
```

`tests/test_model_performance.py` avalia o modelo nos 61 pacientes do conjunto de teste e
falha se alguma métrica ficar abaixo do mínimo. Para validar um modelo novo antes de
substituir o atual:

```bash
MODEL_PATH=caminho/novo_modelo.pkl pytest     # PowerShell: $env:MODEL_PATH="..."; pytest
```

`tests/test_api.py` testa a rota de predição e a validação dos dados de entrada.

O `.pkl` deve ser usado com a mesma versão do scikit-learn em que foi exportado (1.10.0,
fixada em `requirements.txt`).

## Segurança e privacidade

Dados de saúde são dados pessoais sensíveis pela LGPD.

- **Anonimização:** o dataset não tem identificadores diretos. Com dados reais, nome, CPF e
  endereço seriam removidos antes do treino, identificadores necessários para auditoria seriam
  pseudonimizados (hash com salt guardado à parte) e quase-identificadores seriam
  generalizados (idade em faixas, CEP truncado).
- **Minimização:** a API aceita só os 13 atributos do modelo e rejeita qualquer outro campo.
- **Sem armazenamento:** os dados são processados em memória e não são gravados nem logados.
- **Validação:** tipos, faixas e categorias são conferidos antes de os dados chegarem ao modelo.
- **Integridade do modelo:** carregar um pickle executa código, então o `.pkl` só deve vir do
  próprio projeto. Em produção, o hash do arquivo seria conferido antes da carga.
- **Em produção:** HTTPS, autenticação, CORS restrito ao domínio do front-end
  (`CORS_ORIGINS`) e avaliação de viés por sexo, já que ~68% dos pacientes são homens.

## Fonte dos dados

Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). *Heart Disease* [Dataset].
UCI Machine Learning Repository. <https://doi.org/10.24432/C52P4X>
