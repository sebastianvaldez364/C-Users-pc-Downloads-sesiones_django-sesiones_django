# Autenticación con sesiones en Django

Inicio de sesión, página protegida y cierre de sesión con sesiones de Django, cookie segura, expiración de 60 segundos y verificación de regeneración del identificador.

## 1. Instalación y ejecución

Desde la carpeta del proyecto:

```bash
python -m venv venv
# Windows (PowerShell): venv\Scripts\Activate.ps1
# Linux/macOS:          source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python crear_usuarios.py
python manage.py runserver_plus --cert-file cert
```

- `crear_usuarios.py` pide, por consola, el nombre y la contraseña de dos cuentas distintas (por ejemplo `usuario1` y `usuario2`). Las contraseñas no se guardan en el repositorio.
- `runserver_plus --cert-file cert` levanta el servidor por **HTTPS** con un certificado autofirmado que se genera la primera vez. Abre `https://localhost:8000/` y acepta la advertencia del navegador (el certificado es de desarrollo).
- No uses `http://`: la cookie es `Secure` y el navegador no la enviaría.

## 2. Rutas

| URL | Comportamiento esperado |
|---|---|
| `/anonima/` | Crea una sesión anónima y muestra un fragmento (6 caracteres) de su identificador. |
| `/login/` | Formulario de login. Con datos válidos abre sesión y redirige a `/protegida/`. Con datos incorrectos muestra un mensaje y pide reintentar. |
| `/protegida/` | Solo con sesión válida; muestra el nombre del usuario y un fragmento del identificador. Sin sesión redirige a `/login/?next=/protegida/`. |
| `/logout/` | Solo por POST (botón en la página protegida). Destruye la sesión y redirige a `/login/`. |

## 3. Configuración de seguridad (`config/settings.py`)

| Ajuste | Valor | Efecto |
|---|---|---|
| `SESSION_ENGINE` | `django.contrib.sessions.backends.db` | Datos de sesión en el servidor |
| `SESSION_COOKIE_SECURE` | `True` | La cookie solo se envía por HTTPS |
| `SESSION_COOKIE_HTTPONLY` | `True` | JavaScript no puede leer la cookie |
| `SESSION_COOKIE_SAMESITE` | `Lax` | La cookie no se envía en peticiones POST entre sitios |
| `SESSION_COOKIE_AGE` | `60` segundos | Duración de la sesión |
| `SESSION_SAVE_EVERY_REQUEST` | `False` | El plazo no se renueva con cada petición |
| `CSRF_COOKIE_SECURE` | `True` | La cookie CSRF también solo viaja por HTTPS |

### Almacenamiento
Se usa el motor de base de datos. **En Django** permanece, en la tabla `django_session`, el registro con `session_key`, `session_data` (el contenido de la sesión, por ejemplo el id del usuario autenticado) y `expire_date`. **El navegador** recibe únicamente la cookie `sessionid`, un identificador aleatorio sin datos del usuario.

### Elección de SameSite
Se eligió `Lax`: la aplicación usa formularios propios (mismo sitio), por lo que la cookie se envía normalmente, y a la vez no se manda en POST originados en otros sitios, lo que complementa la protección CSRF. `Strict` también funcionaría, pero omite la cookie al llegar desde enlaces externos, lo que obligaría a iniciar sesión de nuevo sin necesidad. `None` expondría la cookie a peticiones entre sitios sin justificación.

### Atributos de la cookie, cifrado en tránsito y firma de datos
- **Atributos de la cookie** (`Secure`, `HttpOnly`, `SameSite`): instrucciones al navegador sobre cuándo enviar la cookie y quién puede leerla. No cifran nada.
- **Cifrado en tránsito (HTTPS/TLS)**: protege el contenido de la comunicación (incluida la cookie) frente a quien intercepta la red. `Secure` hace que la cookie solo se envíe por esa conexión cifrada.
- **Firma de datos**: garantiza que un dato no fue alterado, pero no lo oculta. Django la usa en el motor `signed_cookies`, donde los datos de la sesión viajan dentro de la cookie firmados. Aquí no se usa: con el motor de base de datos la cookie solo lleva el identificador.

### Expiración
La sesión dura **60 segundos**, contados **desde el momento del inicio de sesión**: al estar `SESSION_SAVE_EVERY_REQUEST = False`, navegar no extiende el plazo.

## 4. Pasos para reproducir cada prueba

Para dos cuentas simultáneas usa dos perfiles de navegador (o dos navegadores). Las herramientas de desarrollador están en F12 → pestaña Application/Almacenamiento → Cookies → `https://localhost:8000`.

1. **Acceso sin sesión**: en un perfil sin sesión abre `https://localhost:8000/protegida/`. Debe redirigir al login.
2. **Credenciales incorrectas**: en `/login/` escribe una contraseña errónea. Debe aparecer el mensaje de error; luego abre `/protegida/` y debe seguir pidiendo login.
3. **Cookie de sesión**: inicia sesión por HTTPS y revisa la cookie `sessionid`: deben verse `Secure` y `HttpOnly` marcados y `SameSite = Lax`.
4. **Regeneración del identificador**: abre `/anonima/` y anota/captura el fragmento y el `sessionid` (parcial) de la cookie. Ve a `/login/`, inicia sesión y compara: el identificador debe ser distinto. Para repetir: cierra sesión, abre de nuevo `/anonima/` (el cierre de sesión destruye la sesión anterior y crea una nueva anónima), inicia sesión otra vez y compara de nuevo.
5. **Sesiones simultáneas**: inicia sesión con `usuario1` en el perfil A y con `usuario2` en el perfil B; abre `/protegida/` en ambos. Cada uno muestra su propio nombre.
6. **Cierre de sesión**: en el perfil A pulsa «Cerrar sesión» y vuelve a pedir `/protegida/` en A y en B. A pide login; B conserva el acceso.
7. **Expiración**: inicia sesión, abre `/protegida/`, espera más de 60 segundos y recarga `/protegida/`. Debe pedir login de nuevo.

### Capturas
Nombra cada captura con el caso (por ejemplo `acceso-sin-sesion.png`, `credenciales-incorrectas.png`, `cookie-sesion.png`, `regeneracion-id.png`, `sesiones-simultaneas.png`, `cierre-sesion.png`, `expiracion.png`) y también una de `settings.py` con la configuración. En la de regeneración deja visibles solo unos caracteres de cada identificador y oculta contraseñas y valores completos de cookies.
