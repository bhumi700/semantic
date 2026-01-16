

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
import json
from app.db import SessionLocal, engine
from .product_model import Product
from .embedding import create_embedding
from .vector import add_product_vector, search_similar_products

Product.metadata.create_all(bind=engine)

app = FastAPI(title="AI-Powered Semantic Product Search")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.on_event("startup")
def load_initial_products():
    """
    Load sample products once when the app starts.
    This avoids manually inserting data every time.
    """
    db = SessionLocal()

    if db.query(Product).first():
        db.close()
        return

    with open("data/products.json", "r") as f:
        products = json.load(f)

    for item in products:
        product = Product(
            name=item["name"],
            description=item["description"],
            price=item["price"]
        )
        db.add(product)
        db.commit()
        db.refresh(product)

        vector = create_embedding(product.description)
        add_product_vector(vector, product.id)

    db.close()

@app.post("/product")
def add_product(name: str, description: str, price: float, db: Session = Depends(get_db)):
    """
    Add a new product to the system and index it.
    """
    product = Product(name=name, description=description, price=price)
    db.add(product)
    db.commit()
    db.refresh(product)

    vector = create_embedding(description)
    add_product_vector(vector, product.id)

    return {"message": "Product added successfully"}

@app.get("/search")
def search_products(query: str, db: Session = Depends(get_db)):
    """
    Semantic search endpoint.
    Converts query into an embedding and finds
    similar products using FAISS.
    """
    query_vector = create_embedding(query)
    matched_ids = search_similar_products(query_vector)

    products = db.query(Product).filter(Product.id.in_(matched_ids)).all()
    return products

@app.get("/health")
def health_check():
    return {"status": "running"}
