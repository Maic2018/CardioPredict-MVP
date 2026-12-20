# CardioPredict – Predição de Doença Cardíaca com Machine Learning

MVP da sprint **Engenharia de Sistemas de Software Inteligentes** (PUC-Rio).

Um modelo de classificação treinado no dataset **Heart Disease – Cleveland** (UCI) estima se
um paciente tem doença cardíaca a partir de 13 dados clínicos. O modelo é servido por uma
API Flask e consumido por um front-end React.

> ⚠️ Projeto acadêmico. O resultado **não** substitui avaliação médica.

[![Abrir no Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Maic2018/CardioPredict-MVP/blob/main/notebook/MVP_Doenca_Cardiaca.ipynb)

## Conteúdo do repositório

| Item do enunciado | Onde está |
|---|---|
| Notebook de machine learning (itens 1 a 3) | [`notebook/MVP_Doenca_Cardiaca.ipynb`](notebook/MVP_Doenca_Cardiaca.ipynb) |
| Back-end que carrega o modelo (item 4) | [`backend/`](backend/) |
| Front-end para entrada de dados e exibição da predição (item 4) | [`frontend/`](frontend/) |
| Teste automatizado de desempenho do modelo com PyTest (item 5) | [`backend/tests/test_model_performance.py`](backend/tests/test_model_performance.py) |
| Reflexão sobre segurança e anonimização (item 6) | Seção 11 do notebook e [abaixo](#segurança-e-privacidade) |
| Cópia do dataset | [`data/heart_disease_cleveland.csv`](data/heart_disease_cleveland.csv) |
| Vídeo de apresentação | _link do vídeo_ |

```
├── notebook/        Notebook do Colab (treino, avaliação e exportação do modelo)
├── data/            Cópia do dataset original
├── backend/         API Flask + modelo exportado + testes PyTest
│   ├── ml_model/    heart_disease_model.pkl e conjunto de teste (holdout)
│   └── tests/       Teste de desempenho do modelo e testes da API
└── frontend/        Interface React (Vite + React-Bootstrap)
```

## Resumo do modelo

- **Dados:** 303 pacientes, 13 atributos; alvo binário (doença sim/não), ~46% positivos.
- **Processo:** holdout estratificado (80/20), pipelines com imputação, One-Hot Encoding e
  padronização/normalização, comparação de **KNN, Árvore de Classificação, Naive Bayes e
  SVM** com validação cruzada de 10 folds, e otimização de hiperparâmetros com `GridSearchCV`.
- **Modelo escolhido:** SVM (kernel RBF, `C=1`, `gamma=0.01`) sobre os dados padronizados,
  com probabilidades calibradas (`CalibratedClassifierCV`).

| Métrica (conjunto de teste) | Valor | Requisito mínimo (PyTest) |
|---|---|---|
| Acurácia | 0,885 | 0,80 |
| Recall (classe "com doença") | 0,929 | 0,85 |
| F1 | 0,881 | 0,80 |
| ROC AUC | 0,960 | 0,85 |

## Como executar

### Pré-requisitos
- Python 3.11+ (testado com 3.13)
- Node.js 20+ (testado com 22)

### 1. Back-end (API)

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # Linux/Mac
pip install -r requirements.txt
python app.py
```

A API sobe em `http://localhost:5000`, e a documentação Swagger fica em
**http://localhost:5000/apidocs**.

| Método | Rota | Descrição |
|---|---|---|
| POST | `/api/predict` | Recebe os 13 atributos do paciente e retorna classe e probabilidade |
| GET | `/api/model` | Informações do modelo carregado |
| GET | `/api/health` | Verificação de funcionamento |

Exemplo de requisição:

```bash
curl -X POST http://localhost:5000/api/predict -H "Content-Type: application/json" \
  -d '{"age":62,"sex":1,"cp":4,"trestbps":150,"chol":280,"fbs":1,"restecg":2,"thalach":115,"exang":1,"oldpeak":2.6,"slope":2,"ca":2,"thal":7}'
# {"label": "Com doença cardíaca", "prediction": 1, "probability": 0.9916}
```

### 2. Front-end

Em outro terminal:

```bash
cd frontend
npm install
npm run dev
```

Acesse **http://localhost:5173**. Use os botões **Exemplo: baixo risco** ou **Exemplo: alto
risco** para preencher o formulário rapidamente, e clique em **Analisar paciente**.

> Para apontar para outra URL de API, crie `frontend/.env.local` a partir de `.env.example`.

### Alternativa: Docker

```bash
docker compose up --build
```

API em `http://localhost:5000` e front-end em `http://localhost:8080`. O build da imagem do
back-end **roda os testes**: se o modelo não atingir os requisitos, a imagem não é gerada.

## Teste automatizado do modelo (PyTest)

```bash
cd backend
pytest -v
```

- [`tests/test_model_performance.py`](backend/tests/test_model_performance.py) carrega o modelo
  exatamente como a API carrega e o avalia no conjunto de teste do holdout
  (`ml_model/heart_disease_test.csv`, 61 pacientes que o modelo nunca viu). O teste **falha**
  se acurácia, recall, F1 ou ROC AUC ficarem abaixo dos limites definidos.
- [`tests/test_api.py`](backend/tests/test_api.py) testa a rota de predição e a validação dos
  dados de entrada.

**Substituição do modelo:** para validar um modelo candidato antes de colocá-lo em produção,
rode o teste apontando para o novo arquivo:

```bash
# Windows (PowerShell):  $env:MODEL_PATH="caminho\novo_modelo.pkl"; pytest
MODEL_PATH=caminho/novo_modelo.pkl pytest
```

Se algum teste falhar, o modelo não atende aos requisitos e não deve ser implantado.

> **Versão do scikit-learn:** um modelo `.pkl` só é garantido na mesma versão do
> scikit-learn usada para gerá-lo. O modelo em `backend/ml_model` foi exportado com a
> **1.10.0**, a mesma fixada em `requirements.txt`. Se for re-exportar o modelo pelo Colab,
> use a mesma versão no back-end (a versão é impressa no próprio notebook).

## Segurança e privacidade

Dados de saúde são **dados pessoais sensíveis** pela LGPD. Práticas de desenvolvimento seguro
aplicadas ou recomendadas para este problema:

- **Anonimização:** o dataset não tem identificadores diretos (nome, CPF, endereço). Com
  dados reais, esses campos seriam removidos antes do treino, e identificadores necessários
  para auditoria seriam **pseudonimizados** (hash com *salt* guardado à parte).
  Quase-identificadores seriam **generalizados** (idade em faixas etárias, CEP truncado)
  para reduzir o risco de reidentificação (*k*-anonimato).
- **Minimização:** o modelo usa só os 13 atributos clínicos necessários. A API **rejeita
  campos desconhecidos**: enviar, por exemplo, um `cpf` retorna erro 400.
- **Sem armazenamento:** a API processa os dados em memória e não os persiste nem os grava
  em log (*privacy by design*).
- **Validação de entrada:** tipos, faixas plausíveis e categorias permitidas são validados no
  back-end antes de os dados chegarem ao modelo.
- **Integridade do modelo:** desserializar *pickle* executa código. O `.pkl` só é carregado
  de origem confiável (gerado pelo notebook do projeto). Em produção, recomenda-se validar
  o *hash* do arquivo antes de carregá-lo.
- **Em produção:** HTTPS, autenticação na API, CORS restrito ao domínio do front-end
  (variável `CORS_ORIGINS`) e avaliação de viés por sexo e faixa etária (~68% dos pacientes
  do dataset são homens).

## Fonte dos dados

Janosi, A., Steinbrunn, W., Pfisterer, M., & Detrano, R. (1989). *Heart Disease* [Dataset].
UCI Machine Learning Repository. <https://doi.org/10.24432/C52P4X>
