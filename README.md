# Sistema de Gestión de Finanzas Personales — Backend Django

Aplicación web y API REST desarrollada bajo la arquitectura MVT utilizando Django, Django REST Framework y MySQL para la gestión integral de cuentas financieras, categorías, transacciones y presupuestos personales.

## 1. Arquitectura y Stack Tecnológico
* **Framework Backend:** Django 5.0.x
* **API REST:** Django REST Framework
* **Motor de Base de Datos:** MySQL Server 8.0 (Puerto 3306)
* **Gestión de Configuración:** Python-Decouple
* **Frontend:** Plantillas HTML con herencia, archivos estáticos locales y Bootstrap 5

## 2. Configuración del Entorno Local

### 2.1. Base de Datos y Variables de Entorno
1. Ejecutar el script `sql.sql` en MySQL para crear la base de datos `finanzas_db`.
2. Configurar las credenciales de conexión y `SECRET_KEY` en el archivo `.env` ubicado en la raíz del proyecto.

### 2.2. Instalación y Despliegue
```bash
python -m venv ambiente
.\ambiente\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata tipos_cuenta
python manage.py runserver
```

## 3. Funcionalidades Implementadas

### 3.1. CRUD Web mediante Vistas Basadas en Clases (CBV) y Formularios
Se implementaron formularios centralizados en `finanzas_personales/forms.py` utilizando `ModelForm` y widgets personalizados de Bootstrap, acoplados a vistas genéricas (`ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`) y borrado lógico (`habilitado`) para todas las entidades del modelo:
* **Vista Pública de Bienvenida:** `http://127.0.0`
* **Tipos de Cuenta:** `http://127.0.0finanzas/tipos_cuenta/listado`
* **Cuentas Financieras:** `http://127.0.0finanzas/cuentas/listado`
* **Categorías:** `http://127.0.0finanzas/categorias/listado`
* **Transacciones:** `http://127.0.0finanzas/transacciones/listado`
* **Presupuestos:** `http://127.0.0finanzas/presupuestos/listado`

### 3.2. API REST Acumulativa (Router)
* **Endpoints JSON:** `http://127.0.0finanzas/api/`
* **Panel Administrativo:** `http://127.0.0admin/`
