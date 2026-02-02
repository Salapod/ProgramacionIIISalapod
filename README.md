# Sistema de Citas Veterinarias

Sistema de gestión de citas para una clínica veterinaria desarrollado en Django.

## Requisitos

- Python 3.10+
- Django 5.2

## Configuración y Ejecución

1.  **Clonar o descargar el proyecto** (si aplica).

2.  **Crear y activar entorno virtual**:
    ```powershell
    # Windows
    python -m venv venv
    venv\Scripts\activate
    ```

3.  **Instalar dependencias**:
    ```powershell
    pip install django pillow
    ```

4.  **Aplicar migraciones**:
    ```powershell
    python manage.py migrate
    ```

5.  **Crear superusuario** (para panel administrativo):
    ```powershell
    python manage.py createsuperuser
    ```

6.  **Ejecutar servidor**:
    ```powershell
    python manage.py runserver
    ```

7.  **Acceder al sitio**:
    -   Web: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
    -   Admin: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Características
- Registro y autenticación de usuarios.
- Registro de mascotas con fotos.
- Agendado de citas para servicios veterinarios.
- Panel de administración.
