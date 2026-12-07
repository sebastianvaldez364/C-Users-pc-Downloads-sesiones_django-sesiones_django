import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY", "clave-solo-para-desarrollo-no-usar-en-produccion"
)
DEBUG = True
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

INSTALLED_APPS = [
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django_extensions",  # solo para runserver_plus (HTTPS en desarrollo)
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
USE_TZ = True

# --- Autenticación ---
LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "protegida"
LOGOUT_REDIRECT_URL = "login"

# --- Sesiones ---
# Los datos viven en el servidor (tabla django_session); el navegador solo recibe el ID.
SESSION_ENGINE = "django.contrib.sessions.backends.db"
SESSION_COOKIE_NAME = "sessionid"

# Atributos de la cookie
SESSION_COOKIE_SECURE = True      # solo se envía por HTTPS
SESSION_COOKIE_HTTPONLY = True    # inaccesible desde JavaScript
SESSION_COOKIE_SAMESITE = "Lax"   # no se envía en POST cross-site

# Expiración: 60 segundos, contados desde el inicio de sesión
# (no se renueva en cada petición porque SAVE_EVERY_REQUEST está en False).
SESSION_COOKIE_AGE = 60
SESSION_SAVE_EVERY_REQUEST = False
SESSION_EXPIRE_AT_BROWSER_CLOSE = False

# La cookie CSRF también viaja solo por HTTPS
CSRF_COOKIE_SECURE = True

STATIC_URL = 'static/'
