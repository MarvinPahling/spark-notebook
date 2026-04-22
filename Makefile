NAME = spark_container
# This could be changed based on the task
MOUNT_SRC = ./src
MOUNT_DEST = /home/src
MARIMO_PORT = 2718
SPARK_UI_PORT = 4040
# User Podman or Docker depending on the needs
CONTAINER_ENGINE = podman

all: build run
build:
	$(CONTAINER_ENGINE) build -t $(NAME) .
run:
	$(CONTAINER_ENGINE) run -it --replace --name $(NAME) \
		--volume $(MOUNT_SRC):$(MOUNT_DEST) \
		--publish $(MARIMO_PORT):$(MARIMO_PORT) \
		--publish $(SPARK_UI_PORT):$(SPARK_UI_PORT) \
		$(NAME)
