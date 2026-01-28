# Use an official Python runtime as a parent image
FROM python:3.11-slim

# Set the working directory in the container
WORKDIR /app

# Install system dependencies required for MoviePy, ImageMagick, and FFmpeg
RUN apt-get update && apt-get install -y \
    ffmpeg \
    imagemagick \
    fonts-liberation \
    && rm -rf /var/lib/apt/lists/*

# Fix ImageMagick security policy to allow text handling (common issue in Docker)
RUN sed -i 's/none/read,write/g' /etc/ImageMagick-6/policy.xml

# Copy the requirements file into the container
COPY requirements.txt .

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Create necessary directories if they don't exist
RUN mkdir -p assets/temp assets/output assets/background_music assets/background_videos

# Set environment variable to ensure output isn't buffered
ENV PYTHONUNBUFFERED=1

# Run the scheduler by default
CMD ["python", "scheduler.py"]
