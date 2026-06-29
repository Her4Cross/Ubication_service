from fastapi import FastAPI
from fastapi.responses import FileResponse

from app.location_service import get_locations
from app.print_service import build_zpl_labels, print_labels

app = FastAPI()

@app.get("/ui")
def ui():
    return FileResponse("app/static/index.html")

@app.get("/preview-zpl")
def preview_zpl(loc_from: str, loc_to: str):

    locations = get_locations(loc_from, loc_to)

    if not locations:
        return {
            "status": "error",
            "message": "No existen ubicaciones en ese rango",
            "labels": []
        }

    labels = build_zpl_labels(locations)

    return {
        "status": "ok",
        "count": len(labels),
        "labels": labels
    }

@app.get("/print-zpl")
def print_zpl(loc_from: str, loc_to: str):

    locations = get_locations(loc_from, loc_to)

    if not locations:
        return {
            "status": "error",
            "message": "No existen ubicaciones en ese rango",
            "count": 0
        }

    print_labels(locations)

    return {
        "status": "printed",
        "count": len(locations)
    }