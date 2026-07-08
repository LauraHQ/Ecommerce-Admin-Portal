# E-Commerce Admin Portal — Portafolio Django ORM

<p align="left">
  <img src="https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/Django-6.0.6-092E20?style=for-the-badge&logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/PostgreSQL-17-4169E1?style=for-the-badge&logo=postgresql&logoColor=white" alt="PostgreSQL" />
  <img src="https://img.shields.io/badge/SQLite-3-003B57?style=for-the-badge&logo=sqlite&logoColor=white" alt="SQLite" />
  <img src="https://img.shields.io/badge/Bootstrap-5.3-7952B3?style=for-the-badge&logo=bootstrap&logoColor=white" alt="Bootstrap" />
</p>

## ¿Qué es este proyecto?

Este proyecto representa un **Portal de Administración de E-Commerce** diseñado bajo buenas prácticas de ingeniería de software para Django. Permite realizar la gestión CRUD completa de **Productos** y **Categorías** con validaciones a nivel de base de datos y negocio, optimización de consultas ORM, y una interfaz de usuario estética de alta calidad.

---

## Características Técnicas Destacadas

### 1. Algoritmo de Búsqueda Inteligente y Avanzado

- **Insensibilidad a errores tipográficos (acentos/tildes y letra Ñ):** Implementa un convertidor de expresiones regulares que mapea dinámicamente las vocales (`[aá]`, `[eé]`, etc.) y la `ñ` (`[nñ]`) usando el lookup `__iregex` de Django. Por ejemplo: buscar "audifonos" o "reñir" encontrará resultados independientemente de la ortografía exacta en la base de datos.
- **Búsqueda multitérmino:** Divide la consulta en palabras clave. Buscar "monitor samsung" encontrará productos que contengan ambos términos sin importar el orden exacto (ej. "Monitor Samsung Pro").

### 2. Rendimiento Optimizado (Resolución del Problema N+1)

- Se eliminaron las múltiples consultas recursivas al renderizar la categoría de cada producto mediante la carga adelantada `.select_related('categoria')` en la consulta ORM principal, reduciendo drásticamente la latencia y la carga de la base de datos.

### 3. Integridad Referencial y Manejo de Excepciones

- Las categorías están vinculadas a los productos mediante `on_delete=models.PROTECT`.
- Se implementó un flujo seguro en las vistas utilizando bloques `try/except ProtectedError` para evitar caídas del servidor y alertar amigablemente al usuario si intenta eliminar una categoría que tiene productos activos asociados.

### 4. Inyección Dinámica de Bootstrap 5 en Django Forms

- En lugar de usar renderizado rígido o escribir HTML manual en los formularios, los constructores `__init__` en [forms.py](file:///c:/Users/laura/portafolio_m7_orm/productos/forms.py) inyectan dinámicamente las clases de estilo (`form-control`, `form-select`, `form-check-input`) de acuerdo con la naturaleza de cada campo.

---

## Estructura del Proyecto

```text
portafolio_m7_orm/
│
├── config/                  # Configuración principal del proyecto Django
│   ├── settings.py          # Configuración (con contingencia PostgreSQL/SQLite)
│   ├── urls.py              # Enrutador base
│   └── wsgi.py / asgi.py
│
├── productos/               # Aplicación dedicada a la gestión de catálogo
│   ├── templates/           # Plantillas HTML estructuradas
│   │   ├── categorias/      # CRUD de Categorías
│   │   └── productos/       # CRUD de Productos y base.html
│   ├── static/              # Archivos estáticos
│   │   └── productos/css/   # Hojas de estilo modernas (style.css)
│   ├── forms.py             # Formulario de negocio con inyección CSS
│   ├── models.py            # Modelos del negocio (validators, relaciones PROTECT)
│   ├── tests.py             # Batería completa de pruebas unitarias (13 tests)
│   └── views.py             # Lógica de negocio (búsqueda regex, paginación, control de errores)
│
├── requirements.txt         # Dependencias del proyecto
├── Revision_Producto.md     # Reporte de control de calidad y mejoras
└── README.md                # Documentación del portafolio
```

---

## Instalación y Configuración Local

### 1. Clonar el repositorio y configurar el entorno

```bash
# Crear entorno virtual
python -m venv venv

# Activar el entorno virtual
# En Windows:
venv\Scripts\activate
# En macOS/Linux:
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt
```

### 2. Configurar la base de datos

Si deseas utilizar **PostgreSQL**, crea una base de datos local cambiando las credenciales (definidos en `settings.py`):

- **Base de datos:** `mi_base_datos`
- **Usuario:** `--------`
- **Contraseña:** `--------`

> **Si no deseas configurar PostgreSQL, simplemente ejecuta el proyecto y se creará automáticamente una base de datos SQLite local.**

### 3. Aplicar migraciones y ejecutar

```bash
# Ejecutar migraciones
python manage.py migrate

# Crear superusuario para acceso al panel de administración (opcional)
python manage.py createsuperuser

# Ejecutar el servidor de desarrollo
python manage.py runserver
```

La aplicación estará disponible en: [http://127.0.0.1:8000/productos/](http://127.0.0.1:8000/productos/)

---

## Tests

El proyecto incluye **13 pruebas unitarias** que cubren validaciones de formularios, vistas, restricciones del modelo y filtros de búsqueda avanzados. Para ejecutarlas:

```bash
python manage.py test
```

### Qué evalúan las pruebas:

- Métodos representativos `__str__` de modelos.
- Restricciones de precio mayor a cero y stock no negativo.
- Búsqueda por términos múltiples independientes del orden.
- Búsqueda insensible a acentos/tildes y la letra Ñ.
- Protección e integridad referencial (`ProtectedError`) al eliminar categorías.
- Paginación y vistas de listados de productos y categorías.

---

## Vistas Previas

### 1. Panel Principal

Interfaz interactiva con filtros rápidos, buscador inteligente y etiquetas visuales de estado.

![PANEL PRINCIPAL](assets/panel_principal.png)

### 2. Formulario de Edición

Formulario estilizado en tarjetas limpias, con campos interactivos, interruptores para estados binarios y errores controlados.

![FORMULARIO DE PRODUCTO](assets/form_producto.png)

### 3. Gestión y Listado de Categorías

CRUD limpio de categorías, integrado en la misma barra de navegación con control de eliminación protegida.

![LISTA DE CATEGORIAS](assets/categorias.png)

![BADGE ELIMINACIÓN PROTEGIDA](assets/badge_eliminacion.png)

---

Autor: Laura Hernandez
