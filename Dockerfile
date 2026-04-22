FROM docker.io/astral/uv:python3.12-bookworm-slim

RUN apt-get update 
RUN apt-get install -y --no-install-recommends default-jre-headless procps 
ENV JAVA_HOME=/usr/lib/jvm/default-java

COPY ./pyproject.toml /home/pyproject.toml

WORKDIR /home

RUN ["uv", "sync"]

EXPOSE 2718
EXPOSE 4040

ENTRYPOINT [ "uv", "run", "marimo", "edit", "--host", "0.0.0.0", "--port", "2718"]

