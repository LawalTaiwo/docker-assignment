# Docker Assignment – Love Calculator

## Application overview
This project is a simple Flask-based Love Calculator. Users enter two names and receive a repeatable demonstration compatibility score. The application also records the number of calculations and a short history in Redis.

> The score is for demonstration and entertainment only; it is not a scientific measure of relationship compatibility.

## Project architecture
- **web:** Python Flask application exposed on host port `8081`.
- **redis:** Redis database used to store the calculation counter and history.
- **redis_data:** Named Docker volume that persists Redis data.
- **Docker Compose network:** Compose creates a default network so the `web` service can reach Redis using the hostname `redis`.

## Requirements
- Docker Engine
- Docker Compose plugin
- A Docker Hub account
- A GitHub account

## Build and run with Docker Compose
From the `love-calculator` directory, run:

```bash
docker compose up -d --build
```

Open the application at:

```text
http://localhost:8081
```

Check the containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f
```

Stop the application:

```bash
docker compose down
```

Stop the application without deleting persistent data:

```bash
docker compose down
```

To stop the application and delete its named volume (this permanently deletes the stored Redis data):

```bash
docker compose down -v
```

## How persistent storage works
The Compose file declares a named volume called `redis_data` and mounts it at `/data` inside the Redis container. Redis is configured with append-only persistence (`--appendonly yes`). Calculation totals and history are stored by Redis, so they remain available after the containers are stopped and recreated, provided the named volume is not deleted.

Inspect the volume:

```bash
docker volume ls
docker volume inspect love-calculator_redis_data
```

The exact generated volume name may vary if the Compose project name is changed.

## How the containers communicate
Docker Compose creates a private default network for the project. The Flask container connects to Redis using the service name `redis` on port `6379`. The `REDIS_HOST` environment variable in `compose.yaml` configures this connection. Redis does not need to publish its port to the host.

## Docker image
Build the image locally:

```bash
docker compose build
docker images
```

## Publish the application image to Docker Hub
Replace `YOUR_DOCKERHUB_USERNAME` with your Docker Hub username:

```bash
docker login
docker tag love-calculator:1.0 lawaltaiwo/lovecalc:v1
docker push lawaltaiwo/lovecalc:v1
```

Create the `love-calculator` repository on Docker Hub and set its visibility to **Public**.

**Docker Hub repository:** https://hub.docker.com/r/lawaltaiwo/lovecalc

## GitHub submission
Create a public GitHub repository named `docker-assignment`. Upload this project folder and its screenshots.

**GitHub repository:** https://github.com/YOUR_GITHUB_USERNAME/docker-assignment

## Required screenshots
Save genuine screenshots from your own terminal and browser in the `screenshots/` directory:

1. `docker-images.png` – output of `docker images` showing your application image.
2. `dockerhub-repository.png` – your public Docker Hub repository page showing the pushed image/tag.
3. `docker-volumes.png` – output of `docker volume ls` and, `docker volume inspect`.
4. `docker-network.png` – output of `docker network ls` and `docker network inspect` for the Compose network.
5. `docker-compose.png` – output of `docker compose ps` showing both containers running, alongside the application in the browser if possible.
6. 'localhost-app.png' - out of the application on the web browser.
7. 'Dockerhub-puch' - output of the successfully push

Do not use sample or fabricated screenshots. Capture the commands after successfully running the project.
