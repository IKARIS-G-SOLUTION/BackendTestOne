from app.config.database import categories_collection

categoria_encontrada = categories_collection.find_one(
    {"slug": "category-number-1"}
)

print(categoria_encontrada)