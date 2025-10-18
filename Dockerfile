# 1. Use official Python slim image
FROM python:3.12-slim

# 2. Set working directory inside container
WORKDIR /app

# 3. Copy project files
COPY . /app

# 4. Upgrade pip & install dependencies
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# 5. Expose port
EXPOSE 8000

# 6. Command to run the app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]