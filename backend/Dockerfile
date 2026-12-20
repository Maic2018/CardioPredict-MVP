FROM python:3.13-slim

WORKDIR /app

# Instala as dependências primeiro para aproveitar o cache de camadas do Docker
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copia o código da API e o modelo exportado pelo notebook
COPY . .

# O teste de desempenho roda no build: um modelo abaixo dos requisitos
# impede a geração da imagem (e, portanto, a implantação).
RUN python -m pytest -q

EXPOSE 5000

CMD ["python", "app.py"]
