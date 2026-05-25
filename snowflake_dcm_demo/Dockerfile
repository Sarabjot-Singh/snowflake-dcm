from python:3.12

WORKDIR /app

COPY deploy.py .
COPY requirements.txt .

COPY snowflake_dcm_demo/ ./snowflake_dcm_demo/

RUN pip3 install -r requirements.txt

CMD ["python3", "deploy.py", "snowflake_dcm_demo"]
