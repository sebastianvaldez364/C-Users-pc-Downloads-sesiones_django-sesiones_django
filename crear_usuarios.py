"""Crea las dos cuentas de prueba. Uso: python crear_usuarios.py"""
import getpass
import os

import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
django.setup()

from django.contrib.auth import get_user_model  # noqa: E402

User = get_user_model()

for numero in (1, 2):
    nombre = input(f"Nombre de usuario {numero}: ").strip()
    if not nombre:
        print("Nombre vacío, se omite.")
        continue
    if User.objects.filter(username=nombre).exists():
        print(f"'{nombre}' ya existe, se omite.")
        continue
    clave = getpass.getpass(f"Contraseña para {nombre}: ")
    User.objects.create_user(username=nombre, password=clave)
    print(f"Usuario '{nombre}' creado.")
