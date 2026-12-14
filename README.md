# Docker Final Project - Personal Portfolio (Python Web App)

A personal portfolio web application for Bahrie Veseli served via a lightweight Python HTTP server (`http.server`) inside a Docker container. It presents a hero section, about me, internship experience, skills, education, and contact links.

## Project Structure

- `app.py`: Python web server (`http.server`) serving the portfolio HTML page on port `8000`.
- `Dockerfile`: Builds the container image using `python:3.12-slim` with comments above each instruction.
- `.dockerignore`: Excludes unnecessary files and folders from the Docker build context.
- `.gitignore`: Excludes local/temporary files from Git version control.
- `README.md`: Project overview, build/run commands, and Dockerfile explanation.
- `screenshots/`: Browser screenshots and `docker ps` / `docker images` outputs for `v1` and `v2`.

## How to Build and Run

1. **Build version 1 (`v1`):**
   ```bash
   docker build -t my-project:v1 .