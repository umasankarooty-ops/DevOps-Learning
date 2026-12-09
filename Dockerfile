# Use Python 3.12 as the base image
From python:3.12-slim

# Set working directory
WORKDIR /app

# Copy application code
COPY app.py .

# Run the application
CMD ["python", "applpy"]
