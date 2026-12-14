# Docker Portfolio Project (`v1` & `v2`)

A containerized Python portfolio web application built with Docker. The project includes two versioned builds served on port `8000`:

- **`v1`** — Initial build of the portfolio web application.
- **`v2`** — Updated build featuring visual and UI styling changes (DevOps Emerald theme and updated UI elements).

## Project Structure

- `app.py` — Python HTTP server serving the portfolio page on port `8000`.
- `Dockerfile` — Instructions used to build the Docker image.
- `.dockerignore` — Files and folders excluded from the Docker build context.
- `.gitignore` — Files and folders excluded from Git version control.
- `README.md` — Project overview, build and run instructions, and Dockerfile explanation.
- `screenshots/` — Screenshots of `v1` and `v2`, including browser and terminal captures.

## What Changed in `v2`

- Updated the visual theme and UI styling in `app.py`, introducing the DevOps Emerald theme and refined interface elements.
- Built and run as a separate versioned Docker image (`my-project:v2`), while keeping `my-project:v1` available locally.
- Improved the overall appearance of the portfolio application.

## How to Build and Run

### 1. Build and Run Version `v1`

Build the Docker image:

```bash
docker build -t my-project:v1 .
```

Run the container:

```bash
docker run -d --name project -p 8000:8000 my-project:v1
```

### 2. Build and Run Version `v2`

Stop and remove the existing container before starting `v2` on port `8000`:

```bash
docker stop project && docker rm project
```

Build the `v2` Docker image:

```bash
docker build -t my-project:v2 .
```

Run the `v2` container:

```bash
docker run -d --name project -p 8000:8000 my-project:v2
```

### 3. Open the Application

After starting the container, open your web browser and visit:

```text
http://localhost:8000
```

The portfolio application will be available locally on port `8000`.

### 4. Useful Docker Commands

Check running containers:

```bash
docker ps
```

View container logs:

```bash
docker logs project
```

Stop the container:

```bash
docker stop project
```

Remove the container:

```bash
docker rm project
```

List available Docker images:

```bash
docker images
```

## Dockerfile Explanation

The Dockerfile contains the instructions Docker uses to build the application image.

```dockerfile
# Start from an image that has Python
FROM python:3.12-slim
```
**FROM:** Specifies the base image used to build the container. `python:3.12-slim` provides Python 3.12 with a smaller Linux environment.

```dockerfile
# Work inside the folder /app
WORKDIR /app
```
**WORKDIR:** Sets `/app` as the working directory inside the container. All following commands will execute from this directory.

```dockerfile
# Copy the Python application file from the host into the container
COPY app.py .
```
**COPY:** Copies `app.py` from the project directory on the host machine into the current working directory (`/app`) inside the container.

```dockerfile
# Document that the container listens on port 8000
EXPOSE 8000
```
**EXPOSE:** Documents that the application uses port `8000` inside the container. Port publishing is done separately with the `-p` option when running the container.

```dockerfile
# Run the Python application when the container starts
CMD ["python", "app.py"]
```
**CMD:** Specifies the default command executed when the container starts. It runs the Python application using `python app.py`.

## Technologies Used

- **Python 3.12** — Application development.
- **Docker** — Containerization.
- **Docker Hub** — Base image source.
- **HTML & CSS** — Portfolio interface and styling.

## Project Versions

- **v1:** Initial portfolio application.
- **v2:** Updated portfolio application with the DevOps Emerald theme.

---

**Author:** Bahrie Veseli

**Project:** Docker Portfolio Project