from fastapi import Depends, FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import Sessionlocal, engine
import  database_models
from sqlalchemy.orm import Session

app = FastAPI()
app.add_middleware(
 CORSMiddleware,
allow_origins=["http://localhost:3000"],
allow_methods = ["*"]

 )


database_models.Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "FastAPI successfully"}

products = [
    Product(id=1, name="phone", description="budget phone", price=99, quantity=10),
    Product(id=2, name="laptop", description="gaming laptop", price=999, quantity=6),
    Product(id=3, name="Pen", description="A blue ink pen", price =1.99, quantity=100),
    Product(id=4, name="table", description="A wooden table", price = 199.99, quantity=20)
]


def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = Session()
   
    count = db.query(database_models.Product).count

    
    if count == 0:

     for product in products:
         db.add(database_models.Product(**product.model_dump()))

   
    db.commit()

init_db()


@app.get("/products")
def get_all_products(db:Session = Depends(get_db)):
    # db = Sessionlocal()
    # db.query()

    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/product/{id}")
def get_product_by_id(id:int, db: Session =Depends(get_db)):
   
    db_product = db.query (database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
      return db_product


    return "product not found"

@app.post("/products")
def add_product(product:Product,db:Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    return ("product added succsessfully")


@app.put("/products")
def update_product(id:int,product:Product, db : Session = Depends(get_db)):
     db_product = db.query (database_models.Product).filter(database_models.Product.id == id).first()
     if db_product:
         db_product.name = product.name
         db_product.description = product.description
         db_product.price = product.price
         db_product.quantity =product.quantity
         db.commit()
         return"prodcut updated"
     else:
           return"No product"
    


@app.delete("/product")
def delete_product(id:int ,db : Session = Depends(get_db)):

    db_product = db.query (database_models.Product).filter(database_models.Product.id == id).first()
    if db_product:
        db.delete(db_product)
        db.commit()

    else:
       return "product not found"
    

@app.delete("/deleteuser/{studentroll_no}")
def delete_user(studentroll_no: int, db: Session = Depends(get_db)):
    db_student = db.query(database_models.Studentdetails).filter(database_models.Studentdetails.studentroll_no == studentroll_no ).first()

    if not db_student:
        return "Student not found"

    db.delete(db_student)
    db.commit()

    return "User deleted successfully"

