FROM python:3.12-slim
WORKDIR /app
COPY . /app
# COPY ./.env.prod /app/.env
EXPOSE 3000
RUN pip install --no-cache-dir -r requirements.txt
CMD ["python", "app.py"]