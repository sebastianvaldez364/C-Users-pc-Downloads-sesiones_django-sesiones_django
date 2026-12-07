from django.contrib.auth.decorators import login_required
from django.shortcuts import render


def _fragmento_id(request):
    """Primeros 6 caracteres del ID de sesión, solo para las capturas."""
    clave = request.session.session_key
    return f"{clave[:6]}…" if clave else "(sin sesión)"


def sesion_anonima(request):
    """Crea una sesión anónima para comparar su ID antes y después del login."""
    if not request.session.session_key:
        request.session.create()
    request.session["visita_anonima"] = True
    return render(request, "anonima.html", {"fragmento": _fragmento_id(request)})


@login_required
def protegida(request):
    return render(
        request,
        "protegida.html",
        {"fragmento": _fragmento_id(request)},
    )
