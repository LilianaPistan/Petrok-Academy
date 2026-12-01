# Petrok Academy

Plataforma web y API REST orientada a la capacitación técnica del sector energético e industrial (Oil & Gas), con autenticación, verificación en dos pasos (2FA), registro de alumnos y carrito de compra.

🔗 **Demo en vivo:** [lilianapistan31.pythonanywhere.com](https://lilianapistan31.pythonanywhere.com/)

## Stack
- **Backend:** Python 3, Flask
- **Base de datos:** SQLite
- **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript, Jinja2
- **Configuración:** `python-dotenv`

## Funcionalidades
- Login y registro de usuarios con verificación **2FA** en sesión.
- Catálogo de cursos técnicos con videos y documentos.
- Carrito de compra gestionado en sesión.
- Registro de alumnos y opiniones de cursos.
- Endpoints REST `v1` para autenticación, cursos, alumnos y carrito.

## Seguridad aplicada
- Contraseñas almacenadas con hash seguro (`werkzeug.security`).
- Verificación 2FA previa al acceso a rutas protegidas.
- Consultas SQL parametrizadas en SQLite para prevenir inyección SQL.
- Cookies de sesión configuradas con `HttpOnly`, `SameSite` y soporte `Secure` en HTTPS.

## Endpoints API principales
| Método | Endpoint | Descripción |
| :--- | :--- | :--- |
| `GET` | `/api/v1/health` | Estado del servicio |
| `POST` | `/api/v1/auth/register` | Registro de usuario |
| `POST` | `/api/v1/auth/login` | Inicio de sesión y envío de código 2FA |
| `POST` | `/api/v1/auth/verify-2fa` | Validación de código 2FA |
| `GET` | `/api/v1/courses` | Listado de cursos |
| `GET` / `POST` | `/api/v1/students` | Consulta y registro de alumnos |
| `GET` / `POST` | `/api/v1/cart` | Consulta y carga del carrito |

## Requisitos
- Python 3.10+
- pip

## Instalación
```bash
# 1. Clonar el repositorio
git clone https://github.com/LilianaPistan/Petrok-Academy.git
cd Petrok-Academy

# 2. Crear y activar entorno virtual (Windows)
python -m venv .venv
.venv\Scripts\activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Copiar variables de entorno
copy .env.example .env

# 5. Ejecutar la aplicación
python app.py
