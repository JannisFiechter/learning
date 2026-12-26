FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Create a non-root user
RUN useradd myuser

# Install dependencies
COPY requirements.txt /app/requirements.txt
RUN pip install -r requirements.txt 

# Copy project files into the container
COPY templates /app/templates
COPY app.py /app/app.py

#Set environment variables for the app
ARG VERSION=dev
ENV VERSION=$VERSION

# Expose port 1337 for the app
EXPOSE 1337

# Switch to the non-root user
USER myuser

# Command to run the app
CMD ["gunicorn", "-b", "0.0.0.0:1337", "app:app"]