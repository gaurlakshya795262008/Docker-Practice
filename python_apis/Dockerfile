FROM python:3.13-slim


WORKDIR /app


COPY  requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 8090

CMD ["uvicorn","app:app","--port","8090","--host", "0.0.0.0"]

