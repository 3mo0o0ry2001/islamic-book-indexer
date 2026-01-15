# 1. choose lightweight Python image
FROM python:3.9-slim

# 2. نحدد مكان الشغل جوه الكونتينر
WORKDIR /app

# 3. copy project files to the working directory
COPY . .

# 4. install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. open port 8000
EXPOSE 8000

# 6. أمر التشغيل لما الكونتينر يقوم
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]