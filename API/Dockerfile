FROM python:3.13

WORKDIR /code

COPY ./dependances.txt /code/dependances.txt

RUN pip install --no-cache-dir --upgrade -r /code/dependances.txt

COPY app /code/app

EXPOSE 8080