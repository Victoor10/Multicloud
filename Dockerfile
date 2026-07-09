# 1. Usar una versión ligera de Python como base
FROM python:3.9-slim

# 2. Crear una carpeta llamada /app dentro del contenedor
WORKDIR /app

# 3. Copiar la lista de dependencias al contenedor
COPY requirements.txt .

# 4. Instalar las librerías necesarias
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copiar todo nuestro código (app.py y templates) al contenedor
COPY . .

# 6. Avisar que el contenedor usará el puerto 5000
EXPOSE 5000

# 7. El comando mágico para encender el servidor cuando arranque el contenedor
CMD ["python", "app.py"]