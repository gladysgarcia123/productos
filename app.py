from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Configuración de la base de datos
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///almacen.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Instanciamos SQLAlchemy
db = SQLAlchemy(app)

# definicion del modelo
class Product(db.Model):
    __tablename__ = "products"
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    price = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, default=0)
    
    def __repr__(self):
        return f"Product('{self.name}', {self.price}, {self.stock})"

# funcion para inicializar la base de datos
def init_db():
    with app.app_context():
        db.create_all()
        print(' Tablas creadas satisfactoriamente')

# Operaciones CRUD
def insert_products():
    with app.app_context():
        # Instanciacion d objetos de tipo user
        product1 = Product(name="Laptop Gaming", price=1200.99, stock=10)
        product2 = Product(name="Mouse Inalámbrico", price=25.50, stock=50)
        product3 = Product(name="Teclado Mecánico", price=89.99, stock=25)
        
        # adicion de objetos(registro en la tabla)
        db.session.add(product1)
        db.session.add(product2)
        db.session.add(product3)
        
        # consolida los cambios en la base datos
        db.session.commit()
        print(' Productos insertados')

# consultas a la base de datos
def query_products():
    with app.app_context():
        #  consultar Todos los registros de una tabla
        print(" Todos los productos:")
        todos = Product.query.all()
        for p in todos:
            print(p)
        
        # consultas que cumplan cierta condicion
        print("listados de productos filtrados")
        filtrados = Product.query.filter(Product.price >= 50).all()
        for p in filtrados:
            print(p)
        
        # consulta de un solousuario
        print("obtener un solo registro")
        producto = Product.query.filter_by(id=1).first()
        if producto:
            print(producto)
        else:
            print("producto no encontrado")

# para actualizar registro
def update_product():
    with app.app_context():
        print("\nActualizacion de registro")
        product = Product.query.filter_by(id=1).first()
        
        if product:
            product.name = "Laptop Gaming Ultra"
            product.price = 1350.99
            product.stock = 8
            
            # consolidar los cambios en la base de datos
            db.session.commit()
            print('producto actualizado:',product)
        else:
            print("producto no encontrado")

# eliminar usuarios
def delete_product():
    with app.app_context():
        print("\nEliminacion de registro")
        product = Product.query.filter_by(id=3).first()
        
        if product:
            db.session.delete(product)
            
            # consolida los cambios en la base de datos
            db.session.commit()
            print("producto eliminado stisfactoriamente")
        else:
            print("producto no encontrado")


if __name__ == "__main__":
    init_db()           # 1. Crear tablas
    insert_products()   # 2. Insertar datos
    query_products()    # 3. Consultar
    update_product()    # 4. Actualizar
    delete_product()    # 5. Eliminar
    
   
