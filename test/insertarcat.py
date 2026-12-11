from app.config.database import categories_collection

categorias = [
    {
        "slug": "category-number-2",
        "id": 312,
        "name": "Categoria numero 2",
        "color": "#dce9df",
        "emoji": "🌅",
        "badge": "recomendado"
    },
    {
        "slug": "category-number-3",
        "id": 231,
        "name": "Categoria numero 3",
        "color": "#e5e9d3",
        "emoji": "🎶"
    },
    {
        "slug": "category-number-4",
        "id": 321,
        "name": "Categoria numero 4",
        "color": "#f3e7c9",
        "emoji": "👔"
    },
    {
        "slug": "category-number-5",
        "id": 213,
        "name": "Categoria numero 5",
        "color": "#e3dff0",
        "emoji": "🌍"
    }
]

resultado = categories_collection.insert_many(categorias)

print("¡Categorías insertadas correctamente!")
print("ID del documentos:", len(resultado.inserted_ids))