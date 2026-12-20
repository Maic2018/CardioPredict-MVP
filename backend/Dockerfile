FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Se o modelo não atingir o desempenho mínimo, o build falha e a imagem não é gerada.
RUN python -m pytest -q

EXPOSE 5000

CMD ["python", "app.py"]
