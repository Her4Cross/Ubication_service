from app.zpl_service import generar_zpl_ubicacion
from app.zebra_printer import imprimir_zpl


def build_zpl_labels(locations: list):

    return [
        {
            "stoloc": loc,
            "zpl": generar_zpl_ubicacion(loc)
        }
        for loc in locations
    ]


def print_labels(locations: list):

    for loc in locations:
        zpl = generar_zpl_ubicacion(loc)
        imprimir_zpl(zpl)