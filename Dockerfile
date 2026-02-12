# Use a lightweight Python image
FROM python:3.9-slim

# Set the working directory inside the container
WORKDIR /app

# Copy all files from your current folder to the /app folder in the container
COPY . /app

# Install the necessary libraries
RUN pip install pandas matplotlib seaborn

# Command to run your script when the container starts
CMD ["python", "data_analysis.py"]
