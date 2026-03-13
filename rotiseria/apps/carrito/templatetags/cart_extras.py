from django import template

register = template.Library()


@register.filter
def get_item(dictionary, key):
    """Obtiene un valor de un diccionario por clave, manejando claves numéricas y cadenas."""

    if not dictionary:
        return 0

    # En la sesión los ids se guardan como strings
    return dictionary.get(str(key), dictionary.get(int(key), 0))
