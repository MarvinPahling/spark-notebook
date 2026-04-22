# Notebook Container

This is a cool way learn [Spark](https://spark.apache.org/) using [Marimo](https://marimo.io/) and [UV](https://docs.astral.sh/uv/)
The whole setup is containerized. It uses [Podman](https://podman.io/) by default. If you wish to use [Docker](https://www.docker.com/) instead, just change the `CONTAINER_ENGINE` Variable in the `Makefile`

## How to use

This project uses [Makefiles](https://www.gnu.org/software/make/) to for building.

### Build

```bash
make build
```

or manual with Docker

```bash
docker build -t spark-notebook .
```

### Run

```bash
make run
```

or manual with Docker

```bash
docker run -it --replace --name spark_container \
        --volume ./src:/home/src \
        --publish 2718:2718 \
        --publish 4040:4040 \
        spark_container
```
