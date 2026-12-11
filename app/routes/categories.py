
from fastapi import APIRouter
from app.config.database import categories_collection

router = APIRouter()

@router.get("/categories")
def obtener_categorias():
    categorias = categories_collection.find()

    resultado = []

    for categoria in categorias:
        categoria["_id"] = str(categoria["_id"])
        resultado.append(categoria)

    return resultado


@router.get("/categories/{slug}")
def obtener_categoria(slug: str):
    categoria = categories_collection.find_one(
        {"slug": slug}
    )

    if not categoria:
        return {"mensaje": "Categoría no encontrada, verifica el slug ingresado."}

    categoria["_id"] = str(categoria["_id"])

    return categoria
