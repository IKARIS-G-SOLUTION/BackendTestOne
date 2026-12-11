from app.config.database import products_collection

producto = {
    "slug": "producto-num1",
    "name": "Nombre Producto test 1",
    "category_slug": "category-number-1",
    "marca": "marca x",
    "description": "Descripcion breve o media para el usuario.",
    "price": 12.34,
    "stock": 32,
    "descontformayor": 2,
    "emoji": "🖥️",
    "color": "#f1dfd0",
    "badge": "Popular"
}

resultado = products_collection.insert_one(producto)

print("¡Producto insertado correctamente!")
print("ID del documento:", resultado.inserted_id)