# Petrok Academy

Plataforma educativa para cursos técnicos con autenticación, 2FA, registro de alumnos y carrito de compra.

## Stack
- Flask
- SQLite
- Jinja2
- Bootstrap

## Funcionalidades
- Login y registro de usuarios
- Verificación 2FA en sesión
- Catálogo de cursos con videos y documentos
- Carrito de compra
- Registro de alumnos y opiniones de cursos
- Endpoints REST v1 para autenticación, cursos, alumnos y carrito

## Endpoints API principales
- GET /api/v1/health
- POST /api/v1/auth/register
- POST /api/v1/auth/login
- POST /api/v1/auth/verify-2fa
- GET /api/v1/courses
- GET /api/v1/students
- POST /api/v1/students
- GET /api/v1/cart
- POST /api/v1/cart

## Requisitos
- Python 3.11+
- pip

## Instalación
1. Crear un entorno virtual
   python -m venv .venv
   .venv\Scripts\activate
2. Instalar dependencias
   pip install -r requirements.txt
3. Copiar variables de entorno
   copy .env.example .env
4. Ejecutar la aplicación
   python app.py

## Variables de entorno
- SECRET_KEY: clave secreta para sesiones
- FLASK_DEBUG: activar modo debug
- SESSION_COOKIE_SECURE: habilitar cookie segura en HTTPS
- DATABASE_PATH: ruta de la base de datos local

## Portafolio / venta
Este proyecto está preparado para mostrarse como demo profesional y puede adaptarse para clientes con branding, pagos, panel de administración y API para frontend moderno.
