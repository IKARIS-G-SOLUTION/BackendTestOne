
from app.config.database import products_collection

productos = [
    {
        "slug": "producto-num2",
        "name": "Nombre Producto test 2",
        "category_slug": "category-number-2",
        "marca": "marca x",
        "description": "Descripcion breve o media para el usuario.",
        "price": 23.45,
        "stock": 32,
        "descontformayor": 2,
        "emoji": "💻",
        "color": "#dce9df",
        "badge": "Popular"
    },
    {
        "slug": "producto-num3",
        "name": "Nombre Producto test 3",
        "category_slug": "category-number-3",
        "marca": "marca x",
        "description": "Descripcion breve o media para el usuario.",
        "price": 32.45,
        "stock": 12,
        "descontformayor": 2,
        "emoji": "🖱️",
        "color": "#e5e9d3",
        "badge": "Nuevo"
    },
    {
        "slug": "producto-num4",
        "name": "Nombre Producto test 4",
        "category_slug": "category-number-4",
        "marca": "marca x",
        "description": "Descripcion breve o media para el usuario",
        "price": 24.43,
        "stock": 23,
        "descontformayor": 2,
        "emoji": "📱",
        "color": "#f3e7c9"
    },
    {
        "slug": "producto-num5",
        "name": "Nombre producto test 5",
        "category_slug": "category-number-5",
        "marca": "marca x",
        "description": "Descripcion breve o media para el usuario",
        "price": 14,
        "stock": 22,
        "descontformayor": 2,
        "emoji": "🖨️",
        "color": "#e3dff0"
    },
    {
        "slug": "producto-num6",
        "name": "Nombre producto test 6",
        "category_slug": "category-number-1",
        "marca": "marca x",
        "description": "Descripcion breve o media para el usuario",
        "price": 26,
        "stock": 33,
        "descontformayor": 2,
        "emoji": "⌨️",
        "color": "#d9e8ed"
    }
]

resultado = products_collection.insert_many(productos)

print("¡Productos insertados correctamente!")
print("Cantidad de documentos:", len(resultado.inserted_ids))
