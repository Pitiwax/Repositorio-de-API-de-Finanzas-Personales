# API REST de Finanzas Personales — Backend de Persistencia Relacional

Sistema de servicios web y persistencia de datos relacionales desarrollado bajo la arquitectura MVC/MVT utilizando el framework Django y Django REST Framework para la gestión de flujos financieros personales.

## 1. Arquitectura y Stack Tecnológico
* **Core Engine:** Django 5.0.x
* **API REST Framework:** Django REST Framework 3.18.x
* **Base de Datos Relacional:** MySQL / MariaDB (Puerto estándar 3306)
* **Gestor de Variables de Entorno:** Python-Decouple 3.8.x
* **Conector de Base de Datos:** MySQLclient 2.3.x

## 2. Requisitos Previos y Configuración de Entorno

### 2.1. Configuración de Base de Datos
Previo a la ejecución del backend, se debe inicializar el esquema relacional en el motor local ejecutando las instrucciones contenidas en el script `sql.sql`:
```sql
CREATE DATABASE finanzas_db;
```

### 2.2. Variables de Entorno
La configuración de accesos a la base de datos y la clave secreta de la aplicación (`SECRET_KEY`) se encuentran desacopladas del código fuente y centralizadas en el archivo `.env` ubicado en la raíz del proyecto, de acuerdo con los requerimientos técnicos de la evaluación.

## 3. Procedimiento de Despliegue Local

1. **Inicialización y activación del entorno virtual (VENV):**
   ```bash
   python -m venv ambiente
   .\ambiente\Scripts\Activate.ps1
   ```

2. **Instalación del manifiesto de dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ejecución del pipeline de migraciones y carga de datos estructurales (Fixtures):**
   ```bash
   python manage.py makemigrations finanzas_personales
   python manage.py migrate
   python manage.py loaddata tipos_cuenta
   ```

4. **Lanzamiento del servidor de desarrollo:**
   ```bash
   python manage.py runserver
   ```

