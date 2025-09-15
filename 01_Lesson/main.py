from fastapi import FastAPI,Depends
from models import Product
from database import session,engine
import database_model
from sqlalchemy.orm import Session

api = FastAPI()

database_model.Base.metadata.create_all(bind=engine)

@api.get("/")
def greet():
    return {"message": "Hello, FastAPI!"}

products = [
    Product(id=1, name="Laptop", price=999.99, description="A high-performance laptop", quantity=10),
    Product(id=2, name="Smartphone", price=499.99, description="A latest model smartphone", quantity=25),
    Product(id=3, name="Headphones", price=199.99, description="Noise-cancelling headphones", quantity=15),
]   

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()



def init_db():
    db = Session()
    
    count = db.query(database_model.Product).count
    
    if count ==0:
        for product in products:
            db.add(database_model.Product(**product.model_dump()))

    db.commit()

init_db()

@api.get("/product")
def list_products(db: Session = Depends(get_db)):
    # db connection
    db_products = db.query(database_model.Product).all()
    # query
    return {"products": db_products}

@api.get("/product/{product_id}")
def get_product(product_id: int,db: Session = Depends(get_db)):
    db_product = db.query(database_model.Product).filter(database_model.Product.id==product_id).first()
    
    if db_product.id == product_id:
        return db_product
    return {"error": "Product not found"}

@api.post("/product")
def create_product(product: Product, db: Session = Depends(get_db)):
    #products.append(product)
    db.add(database_model.Product(**product.model_dump()))
    db.commit()
    return {"message": "Product created successfully", "product": product}

@api.put("/product/{product_id}")
def update_product(product_id:int,product:Product):
    for i in range(len(products)):
        if products[i].id == product_id:
            products[i] = product
            return {"message": "Product Updated successfully", "product": product}
        
    return {"message": "Product Not found to update", "Product Id":product_id}

@api.delete("/product/{product_id}")
def delete_product(product_id:int):
    for i in range(len(products)):
        if products[i].id == product_id:
            del products[i]
            return {"message": "Product Deleted successfully"}
    
    return {"message": "Product Not found to update", "Product Id":product_id}