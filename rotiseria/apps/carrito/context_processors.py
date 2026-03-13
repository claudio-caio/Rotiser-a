from django.utils import timezone

from apps.negocio.models import Negocio


def obtener_horario_activo():
    """Retorna el objeto Negocio que define el horario de atención (o None)."""

    return Negocio.obtener_activo()


def rotiseria_abierta():
    """Devuelve True/False según la configuración de horario en el modelo.

    Si no hay ningún objeto `Negocio` configurado, asumimos que la rotisería está abierta.
    Esto evita bloquear la funcionalidad cuando aún no se ha creado el registro en admin.
    """

    negocio = obtener_horario_activo()
    if not negocio:
        return True

    return negocio.esta_abierto()


def horario_atencion(request):
    """Context processor para inyectar el estado de apertura en las plantillas."""

    abierto = rotiseria_abierta()

    if abierto:
        estado_rotiseria = "abierto"
        color_estado = "success"  # Bootstrap usa "success" para color verde
    else:
        estado_rotiseria = "cerrado"
        color_estado = "danger"  # Bootstrap usa "danger" para color rojo

    return {
        "estado_rotiseria": estado_rotiseria,
        "color_estado": color_estado,
    }


def total_productos_carrito(request):
    """Devuelve la cantidad total de productos en el carrito activo."""

    carrito = request.session.get("cart", {})
    total_productos = sum(int(cantidad) for cantidad in carrito.values())

    return {"total_productos": total_productos}
