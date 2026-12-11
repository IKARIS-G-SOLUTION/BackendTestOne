from app.config.database import categories_collection

categorias = categories_collection.find()

for categoria in categorias:
    print(categoria)