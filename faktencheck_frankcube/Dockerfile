FROM python:3.12-slim
WORKDIR /app
RUN pip install --no-cache-dir "anthropic>=2.25"
COPY app/ /app/app/
COPY daten/behauptungen_seed.json /app/daten/behauptungen_seed.json
ENV PORT=8093 DATEN_DIR=/daten PYTHONUNBUFFERED=1
VOLUME ["/daten"]
EXPOSE 8093
CMD ["python3", "/app/app/server.py"]
