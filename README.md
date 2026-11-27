# Sistema de Gestión de Finanzas Personales — Backend & API REST

Aplicación web empresarial y servicio API RESTful desarrollado bajo el patrón arquitectónico **MVT (Model-View-Template)** con **Django 5.0** y **Django REST Framework**. El sistema permite administrar de forma integral el flujo de capital personal mediante entidades relacionales persistidas en **MySQL**, integrando tanto vistas web interactivas basadas en clases (CBV) como endpoints JSON asíncronos.

---

## 1. Arquitectura y Stack Tecnológico

* **Core Framework:** Django 5.0.x
* **API RESTful:** Django REST Framework (DRF)
* **Motor de Base de Datos:** MySQL Server 8.0 (Conector `mysqlclient`)
* **Gestión de Configuración:** `python-decouple` (Desacoplamiento mediante variables de entorno)
* **Frontend & UI:** HTML5, Django Template Language (DTL), JavaScript (Fetch API) y Bootstrap 5 (archivos estáticos locales)
* **Control de Versiones:** Git & GitHub

---

## 2. Estructura del Proyecto

```text
Repositorio-de-API-de-Finanzas-Personales/
├── drf/                                # Configuración núcleo del proyecto Django
│   ├── settings.py                     # Configuración de DB, apps, estáticos y decouple
│   ├── urls.py                         # Enrutador global (Admin, Bienvenida y App)
│   └── wsgi.py / asgi.py               # Puntos de entrada del servidor
├── finanzas_personales/                # Aplicación principal de negocio
│   ├── fixtures/                       # Datos iniciales precargados (JSON)
│   │   └── tipos_cuenta.json
│   ├── migrations/                     # Historial de migraciones del ORM
│   ├── templates/                      # Plantillas HTML con herencia
│   │   ├── base.html
│   │   └── finanzas_personales/
│   │       ├── bienvenida.html
│   │       ├── categorias/             # CRUD HTML (Lista, Form, Detalle, Eliminar)
│   │       ├── cuentas/                # CRUD HTML (Lista, Form, Detalle, Eliminar)
│   │       ├── presupuestos/           # CRUD HTML (Lista, Form, Detalle, Eliminar)
│   │       ├── tipos_cuenta/           # CRUD HTML (Lista, Form, Detalle, Eliminar)
│   │       └── transacciones/          # CRUD HTML (Lista, Form, Detalle, Eliminar)
│   ├── admin.py                        # Registro de modelos en Django Admin
│   ├── forms.py                        # ModelForms con widgets personalizados y borrado lógico
│   ├── models.py                       # Definición de entidades relacionales y reglas de negocio
│   ├── serializer.py                   # Serializadores JSON para la API REST
│   ├── urls.py                         # Rutas de vistas CBV y DefaultRouter de DRF
│   └── views.py                        # Controladores (ViewSets y CBV nativas)
├── static/                             # Recursos estáticos locales (Bootstrap CSS/JS)
├── .env                                # Variables de entorno desacopladas
├── manage.py                           # Utilidad de línea de comandos de Django
├── requirements.txt                    # Manifiesto de dependencias congeladas
├── sql.sql                             # Script DDL/DCL de creación de DB, usuario y privilegios
└── README.md                           # Documentación técnica del proyecto
```

---

## 3. Modelo de Datos Relacional

El esquema de persistencia en MySQL está compuesto por 5 entidades principales gestionadas por el ORM de Django, todas equipadas con auditoría temporal (`created_at`, `updated_at`) y soporte para eliminado lógico (`habilitado`):

1. **`TipoCuenta`:** Clasificación base de instrumentos financieros (Efectivo, Débito/Cuenta Bancaria, Tarjeta de Crédito).
2. **`Cuenta`:** Cuentas específicas pertenecientes al usuario, vinculadas mediante llave foránea a `TipoCuenta`, con control de `balance_inicial`.
3. **`Categoria`:** Clasificación de movimientos financieros diferenciados por flujo (`INGRESO` o `EGRESO`).
4. **`Transaccion`:** Registro transaccional de movimientos monetarios asociados a una `Cuenta` y una `Categoria`, con monto, fecha y descripción.
5. **`Presupuesto`:** Definición de topes financieros (`monto_limite`) asignados a una `Categoria` dentro de un rango de fechas (`fecha_inicio` - `fecha_fin`).

---

## 4. Guía de Instalación y Despliegue Local

### 4.1. Preparación de la Base de Datos (MySQL)
Ejecutar las sentencias contenidas en el archivo `sql.sql` dentro del motor MySQL local para inicializar el esquema y el usuario con privilegios:
```sql
CREATE DATABASE IF NOT EXISTS finanzas_db;
CREATE USER 'usuario_finanzas'@'localhost' IDENTIFIED BY 'Finanzas2026.*';
GRANT ALL PRIVILEGES ON finanzas_db.* TO 'usuario_finanzas'@'localhost';
FLUSH PRIVILEGES;
```

### 4.2. Configuración del Entorno Virtual y Dependencias
1. **Clonar el repositorio:**
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd Repositorio-de-API-de-Finanzas-Personales
   ```

2. **Crear y activar el entorno virtual (Windows PowerShell):**
   ```bash
   python -m venv ambiente
   .\ambiente\Scripts\Activate.ps1
   ```

3. **Instalar dependencias exactas:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Verificar variables de entorno:**
   Confirmar que el archivo `.env` en la raíz del proyecto contenga las variables `SECRET_KEY`, `DEBUG`, `NAME`, `USER`, `PASSWORD`, `HOST` y `PORT` alineadas con la instancia local de MySQL.

### 4.3. Migraciones, Datos Iniciales y Ejecución
```bash
# Aplicar estructura de tablas en MySQL
python manage.py migrate

# Cargar datos semilla obligatorios (Tipos de Cuenta)
python manage.py loaddata tipos_cuenta

# Crear superusuario para administración interna
python manage.py createsuperuser

# Levantar el servidor de desarrollo
python manage.py runserver
```

---

## 5. Arquitectura de Rutas y Endpoints

### 5.1. Interfaz Web — CRUD mediante Vistas Basadas en Clases (CBV)
Todas las entidades cuentan con operaciones completas de **Listado (`ListView`)**, **Detalle (`DetailView`)**, **Creación (`CreateView`)**, **Edición (`UpdateView`)**, **Eliminación física con confirmación (`DeleteView`)** y **Eliminado lógico (`CambiarEstado` vía Fetch/POST)** respaldadas por `ModelForm` y widgets Bootstrap centralizados en `forms.py`:

* **Vista Pública de Bienvenida:** `http://127.0.0`
* **Módulo Tipos de Cuenta:** `http://127.0.0finanzas/tipos_cuenta/listado`
* **Módulo Cuentas Financieras:** `http://127.0.0finanzas/cuentas/listado`
* **Módulo Categorías:** `http://127.0.0finanzas/categorias/listado`
* **Módulo Transacciones:** `http://127.0.0finanzas/transacciones/listado`
* **Módulo Presupuestos:** `http://127.0.0finanzas/presupuestos/listado`

### 5.2. Servicios Web — API RESTful (Django REST Framework)
Expuestos automáticamente mediante `DefaultRouter` soportando métodos `GET`, `POST`, `PUT`, `PATCH` y `DELETE` en formato JSON:

* **Raíz de la API:** `http://127.0.0finanzas/api/`
* **Endpoint Tipos de Cuenta:** `http://127.0.0finanzas/api/tipos_cuenta/`
* **Endpoint Cuentas:** `http://127.0.0finanzas/api/cuentas/`
* **Endpoint Categorías:** `http://127.0.0finanzas/api/categorias/`
* **Endpoint Transacciones:** `http://127.0.0finanzas/api/transacciones/`
* **Endpoint Presupuestos:** `http://127.0.0finanzas/api/presupuestos/`

### 5.3. Administración Nativa
* **Panel Django Admin:** `http://127.0.0admin/`
