# Proyecto: CRUD de Alta Disponibilidad (Escenario D)

**Asignatura:** MultiCloud
**Autores:** Victor Monje y Jhonny Navarro

## Descripción del Proyecto
Esta aplicación es un sistema CRUD (Crear, Leer, Actualizar, Eliminar) diseñado para gestionar la información de los clientes (Alumnos). La arquitectura implementada corresponde al **Escenario D (Local Backend + Nube DB)**, garantizando la alta disponibilidad de los datos.

## Arquitectura y Tecnologías
* **Frontend:** HTML5, CSS (Bootstrap 5) renderizado desde el servidor.
* **Backend:** Python con el micro-framework Flask (Puerto 5000).
* **Persistencia:** Base de datos relacional MariaDB alojada en Aiven Cloud.
* **Infraestructura:** Contenedorización completa utilizando Docker y Docker Compose.

## Justificación de Alta Disponibilidad (HA)
El sistema desacopla el almacenamiento de datos del procesamiento lógico. Ante una falla catastrófica del servidor local o del contenedor Docker, la base de datos se mantiene intacta en la nube de Aiven. Al restaurar el servicio local, la aplicación recupera inmediatamente el 100% de los registros sin pérdida de información.

## Instrucciones de Instalación y Ejecución

### Prerrequisitos
* Docker y Docker Desktop instalados en el sistema.
* Conexión a Internet activa (para conectar con la base de datos en la nube).

### Pasos para levantar el entorno
1. Clonar este repositorio en tu máquina local.
2. Abrir una terminal en la carpeta raíz del proyecto.
3. Ejecutar el siguiente comando para construir y levantar los contenedores:
   ```bash
   docker compose up --build


## Una vez que la terminal indique que el servidor está corriendo, abrir un navegador web e ingresar a:
http://127.0.0.1:5000

## Detener la aplicacion 
Para apagar el servidor, presiona Ctrl + C en la terminal donde se está ejecutando Docker.