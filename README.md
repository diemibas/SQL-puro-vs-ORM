# SQL puro vs ORM – Ejemplo práctico

Este repositorio muestra un ejemplo práctico comparando el uso de consultas en **SQL puro** y un **ORM** al conectar con una base de datos relacional.

El proyecto consta de un Script en Python que se encarga de comunicarse con una base de datos PostgreSQL corriendo en un contenedor de docker. Se puede evidenciar como agregar un registro, definir los modelos de la base de datos con código y consultar la lista registros.

---

## 🎯 ¿Qué demuestra este proyecto?

- Cómo interactuar con una base de datos usando **SQL puro**
- Cómo modelar entidades usando un **ORM**
- Diferencias en legibilidad, mantenibilidad y velocidad de desarrollo

---

## 🛠️ Tech Stack

- Backend: (Python)
- Base de datos: (PostgreSQL)
- ORM: (SQLAlchemy)
- SQL: Consultas escritas manualmente

---

## 🚀 Cómo ejecutar el proyecto (resumen)

### Pre-requisitos
- Docker
- Python
- Poetry
- Git

### Pasos

1. Clona el repositorio

2. Inicializa la Base de datos.

Ejecutar el siguiente comando de docker para crear un contenedor con el servicio de la base de datos PostgreSQL. Definir las variables de entorno POSTGRES_PASSWORD, POSTGRES_DB.

```bash
docker run -d --rm --name postgresql-server -e POSTGRES_PASSWORD=password -e POSTGRES_DB=condo -e POSTGRES_USER=diemibas -p 5432:5432 postgres:latest
```
Comprobar que el contenedor esta en ejecución con el siguiente comando
```bash
docker ps
```
**Nota:** Para el objetivo de este repositorio y la facilidad de ejecución no se manejara la seguridad de las credenciales

3. Instala el entorno virtual y las dependencias del proyecto

Iniciamos el entorno virtual de python e instalamos las dependencias
```bash
poetry init
```
Si te encuentras en entornos linux o Mac
```bash
poetry env activate
```

Si te encuentras en entornos Window
```bash
Invoke-Expression (poetry env activate)
```

4. Ejecuta el programa  
Ubicate dentro de la carpeta */src* y ejecuta el siguiente comando

```bash
python main.py
```

---

## 📎 Artículo relacionado

Este repositorio acompaña un artículo donde explico mi experiencia personal y los aprendizajes detrás de este ejemplo:

👉 *(Link al artículo de LinkedIn)*

