from python:3.12

WORKDIR /app

COPY deploy.py .
COPY requirements.txt .

COPY {{ cookiecutter.project_name }}/ ./{{ cookiecutter.project_name }}/

RUN pip3 install -r requirements.txt

CMD ["python3", "deploy.py", "{{ cookiecutter.project_name }}"]

