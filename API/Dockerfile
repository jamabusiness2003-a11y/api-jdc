FROM python:3.13

ENV LANG=C.UTF-8
ENV LC_ALL=C.UTF-8

WORKDIR /code

COPY ./dependances.txt /code/dependances.txt

RUN pip install --no-cache-dir --upgrade -r /code/dependances.txt

COPY . /code

EXPOSE 8080