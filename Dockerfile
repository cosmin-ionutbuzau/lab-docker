FROM python:3
WORKDIR /app
COPY .idea .
CMD ["python", "main.py"]