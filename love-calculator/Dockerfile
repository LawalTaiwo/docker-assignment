# start with a Python base image
FROM python:3.12-slim
#set the working directory  inside the container
WORKDIR /app
COPY requirements.txt .
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .
EXPOSE 5000
CMD ["python", "app.py"]

