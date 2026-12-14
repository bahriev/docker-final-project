# start from an image that has Python
FROM python:3.12-slim

# work inside the folder /app​
WORKDIR /app

# Copy the Python application file from the host into the container
COPY app.py .

# Document that the container listens on port 8000
EXPOSE 8000

# Run the Python application when the container starts
CMD ["python", "app.py"]