from fastapi import FastAPI
from app.config.database import categories_collection, products_collection

app = FastAPI()

# endpoint de prueba inicial
@app.get("/")
def inicio():
    return {"mensaje": "Bienvenido a la API"}

@app.get("/categories")
def obtener_categorias():
    categorias = categories_collection.find()

    resultado = []

    for categoria in categorias:
        categoria["_id"] = str(categoria["_id"])
        resultado.append(categoria)

    return resultado

@app.get("/products")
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

@app.get("/products/{slug}")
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

@app.get("/categories/{slug}")
def obtener_categoria(slug: str):
    categoria = categories_collection.find_one(
        {"slug": slug}
    )
    if not categoria:
        return {"mensaje": "Categoría no encontrada, verifica el slug ingresado."}

    categoria["_id"] = str(categoria["_id"])

    return categoria