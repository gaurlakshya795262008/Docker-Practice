# Docker Command Reference Guide

A practical reference for working with Docker containers, images, port mapping, volumes, and application deployment.

> **Note:** Commands are based on the original notes. Replace example names, paths, ports, and image names with the values used in your own project.

## 1. Running and Managing Containers

### Run an Ubuntu container interactively

```bash
docker run -it ubuntu
```

- `docker run` creates and starts a new container from an image.
- `-i` keeps standard input open.
- `-t` allocates a terminal.
- `ubuntu` is the image used to create the container.

Once inside the Ubuntu container, you can use Linux commands:

```bash
ls
exit
```

- `ls` lists files and directories in the current directory.
- `exit` leaves the container's interactive shell.

### List containers

```bash
docker ps -a
```

Lists all containers, including containers that have stopped.

```bash
docker container ls
docker container ls -a
```

- `docker container ls` lists running containers.
- `docker container ls -a` lists all containers, including stopped ones.

### Remove a container

```bash
docker rm <container_name_or_id>
```

Removes a stopped container by its name or ID. A running container generally needs to be stopped before it can be removed.

### Create a container with a custom name

```bash
docker run -it --name meow_AI ubuntu
```

The `--name` option assigns a custom name to the container. In this example, the container is named `meow_AI`.

### Start an existing container

```bash
docker start meow_ai
```

Starts a container that already exists but is stopped.

### Enter an existing container

```bash
docker exec -it meow_ai bash
```

Runs `bash` inside the running `meow_ai` container and opens an interactive terminal.

### Run a command inside a container

```bash
docker exec meow_ai ls
```

Runs the `ls` command inside the running container and displays the result in the current terminal.

```bash
docker exec meow_ai mkdir Hello
```

Creates a directory named `Hello` inside the container.

### Automatically remove a container when it exits

```bash
docker run -it --rm --name meow_ai ubuntu
```

Creates and starts a new Ubuntu container named `meow_ai`. The `--rm` option automatically removes the container after it exits.

---

## 2. Docker Images

### List downloaded images

```bash
docker images
```

Displays Docker images available locally, including image names, tags, IDs, and sizes.

### Remove an image

```bash
docker rmi <image_id>
```

Removes a local image by its image ID. Docker may require containers that use the image to be removed first.

### Download an image from a registry

```bash
docker pull python:3.13-slim
```

Downloads the `python` image with the `3.13-slim` tag from the default Docker registry.

- `python` is the image name.
- `3.13-slim` is the image tag, identifying a specific image variant.

---

## 3. Port Mapping

Port mapping allows a service running inside a container to be accessed through a port on the host computer.

### Run an Nginx container

```bash
docker run -it --name my_server nginx
```

Creates and starts a container named `my_server` using the Nginx image.

### Map a host port to a container port

```bash
docker run -it -p 9000:80 --name my_server nginx
```

The `-p` option publishes a container port on the host.

In `9000:80`:

- `9000` is the port on the host computer.
- `80` is the port inside the container, where Nginx listens by default.

You can access the published service through the host's port `9000`, for example at `http://localhost:9000`.

### Run the container in detached mode

```bash
docker run -d -p 9000:80 --name my_server nginx
```

- `-d` runs the container in the background (detached mode).
- `-p 9000:80` maps host port `9000` to container port `80`.

This starts the Nginx container without keeping the terminal attached to its interactive output.

---

## 4. Docker Volumes and Shared Data

Volumes and bind mounts allow data to be stored separately from a container's writable layer. This can help preserve files when containers are removed or replaced.

### Mount a Windows folder into a container

```bash
docker run -it -v "C:\Users\gaurl\OneDrive\Desktop\Docker_Volumes\data:/home/data" --name volume_container ubuntu
```

This example mounts a folder from the Windows host into the Ubuntu container.

- The path before the colon (`:`) is the host folder.
- The path after the colon is the folder inside the container.
- `-v` specifies the mount.

Inside the container, the host folder's contents can be accessed at `/home/data`.

> Make sure the Windows host path exists and is accessible to Docker. The original note included `/home/data (or users)`; use the exact container directory you intend to mount.

### Create a file inside the mounted directory

```bash
touch db_backup.json
```

Creates an empty file named `db_backup.json` in the current directory.

To ensure the file is created in the mounted folder, first move into that directory:

```bash
cd /home/data
touch db_backup.json
```

Because `/home/data` is mounted from the host, the file should also appear in the corresponding Windows folder.

---

## 5. Building a Docker Image from a Dockerfile

A `Dockerfile` contains instructions for building a Docker image for an application.

The following commands are examples of building and running application images from a project directory containing a suitable `Dockerfile`.

### Build an image

```bash
docker build -t node_apis .
```

- `docker build` builds an image using a Dockerfile.
- `-t node_apis` assigns the image the tag `node_apis`.
- `.` tells Docker to use the current directory as the build context.

### Build without using the build cache

```bash
docker build --no-cache -t node_apis .
```

The `--no-cache` option tells Docker not to reuse cached build layers for this build.

### Run the application container

```bash
docker run -d --rm -p 4000:3000 --name api_server node_apis
```

- `-d` runs the container in the background.
- `--rm` removes the container after it stops.
- `-p 4000:3000` maps host port `4000` to container port `3000`.
- `--name api_server` gives the container a custom name.
- `node_apis` is the image used to create the container.

If the application listens on port `3000` inside the container, it can be reached through port `4000` on the host.

---

## 6. Docker for Node.js Applications

For a Node.js project, the general workflow in these notes is:

1. Create a suitable `Dockerfile` in the project directory.
2. Build the Docker image:

   ```bash
   docker build -t node_apis .
   ```

3. Optionally rebuild without cache:

   ```bash
   docker build --no-cache -t node_apis .
   ```

4. Run the container:

   ```bash
   docker run -d --rm -p 4000:3000 --name api_server node_apis
   ```

The port mapping assumes that the Node.js application listens on port `3000` inside the container.

---

## 7. Docker for Python Applications

### Generate a requirements file

```bash
pip freeze > requirements.txt
```

Writes the Python packages installed in the current environment, including their versions, to `requirements.txt`.

This file can be used to install the project's dependencies in another environment.

### Run a FastAPI application

The original notes include these options:

```bash
fastapi run app.py
```

Or:

```bash
uvicorn app:app --port 2789
```

The Uvicorn command assumes that the Python file is `app.py` and that it contains an ASGI application object named `app`.

### Build a FastAPI Docker image

```bash
docker build -t fastapi_server .
```

Builds an image from the Dockerfile in the current directory and tags it as `fastapi_server`.

### Run the FastAPI container

```bash
docker run -d --rm -p 1900:8090 --name fast_server fastapi_image
```

- `-d` runs the container in the background.
- `--rm` removes the container after it stops.
- `-p 1900:8090` maps host port `1900` to container port `8090`.
- `--name fast_server` sets the container name.
- `fastapi_image` is the image name supplied in the original command.

> **Important:** The image name in this run command (`fastapi_image`) differs from the image tag built in the previous command (`fastapi_server`). Use the same image name in both commands, unless you have separately created an image named `fastapi_image`. Also ensure the FastAPI server listens on port `8090` inside the container.

---

## 8. Docker Compose

### Start services

```bash
docker-compose up
```

Starts the services defined in the Compose configuration file, typically `docker-compose.yml` or `compose.yaml`.

Docker Compose is useful for running multiple related containers together, such as an API server and a database.

The original note describes this as starting a service or multiple services simultaneously.

---

## Quick Reference

| Command | Purpose |
| --- | --- |
| `docker run -it ubuntu` | Create and start an interactive Ubuntu container |
| `docker ps -a` | List all containers |
| `docker container ls` | List running containers |
| `docker rm <name_or_id>` | Remove a container |
| `docker images` | List local images |
| `docker rmi <image_id>` | Remove a local image |
| `docker start <container>` | Start an existing stopped container |
| `docker exec -it <container> bash` | Open a shell inside a running container |
| `docker pull <image:tag>` | Download an image |
| `docker build -t <name> .` | Build an image from the current directory |
| `docker run -d -p <host>:<container> <image>` | Run a container in the background with port mapping |
| `docker-compose up` | Start services defined in a Compose file |
