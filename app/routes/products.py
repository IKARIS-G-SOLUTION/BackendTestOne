from fastapi import APIRouter
from app.config.database import products_collection, categories_collection

router = APIRouter()

@router.get("/products")
def obtener_productos():
    productos = products_collection.find()

    resultado = []

    for producto in productos:
        categoria = categories_collection.find_one(
            {"slug": producto["category_slug"]}
        )

        producto["_id"] = str(producto["_id"])

        if categoria:
            categoria.pop("_id")
            producto["category"] = categoria

        producto.pop("category_slug")

        resultado.append(producto)

    return resultado

@router.get("/products/{slug}")
def obtener_producto(slug: str):
    producto = products_collection.find_one(
        {"slug": slug}
    )
    if not producto:
            return {"mensaje": "Producto no encontrado, verifica el slug ingresado."}
    
    producto["_id"] = str(producto["_id"])

    categoria = categories_collection.find_one(
    {"slug": producto["category_slug"]}
    )

    if categoria:
        categoria.pop("_id")
        producto["category"] = categoria

    producto.pop("category_slug")

    return producto