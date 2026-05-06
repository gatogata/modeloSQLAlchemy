# Vidal Jaime Calle Mayta - 7C - TEII
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///biblioteca.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# TABLA INTERMEDIA (N-M)
libro_genero = db.Table('libro_genero',
    db.Column('libro_id', db.Integer, db.ForeignKey('libro.id'), primary_key=True),
    db.Column('genero_id', db.Integer, db.ForeignKey('genero.id'), primary_key=True)
)

# MODELOS
class Autor(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    nacionalidad = db.Column(db.String(100))

    # Relación 1-N
    libros = db.relationship('Libro', backref='autor', cascade="all, delete")

class Libro(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100), nullable=False)
    anio = db.Column(db.Integer)

    autor_id = db.Column(db.Integer, db.ForeignKey('autor.id'))

    # Relación N-M
    generos = db.relationship('Genero', secondary=libro_genero, backref='libros')

class Genero(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)


# FUNCIONES REQUERIDAS
# 1. Crear BD
def init_db():
    db.create_all()
    print("Base de datos creada")

# 2. Insertar datos
def insertar_datos():

    # Autores
    a1 = Autor(nombre="Gabriel García Márquez", nacionalidad="Colombiano")
    a2 = Autor(nombre="Isaac Newton", nacionalidad="Inglés")
    a3 = Autor(nombre="Stephen Hawking", nacionalidad="Británico")

    # Géneros
    g1 = Genero(nombre="Ficción")
    g2 = Genero(nombre="Ciencia")
    g3 = Genero(nombre="Historia")
    g4 = Genero(nombre="Tecnología")

    # Libros
    l1 = Libro(titulo="Cien años de soledad", anio=1967, autor=a1)
    l2 = Libro(titulo="El amor en los tiempos del cólera", anio=1985, autor=a1)
    l3 = Libro(titulo="Principia Mathematica", anio=1687, autor=a2)
    l4 = Libro(titulo="Historia del tiempo", anio=1988, autor=a3)
    l5 = Libro(titulo="El universo en una cáscara de nuez", anio=2001, autor=a3)

    # Asociaciones N-M
    l1.generos.append(g1)
    l2.generos.append(g1)

    l3.generos.append(g2)

    l4.generos.extend([g2, g3])
    l5.generos.extend([g2, g4])

    db.session.add_all([a1, a2, a3, g1, g2, g3, g4, l1, l2, l3, l4, l5])
    db.session.commit()

    print("Datos insertados correctamente")

# 3. Consultar datos
def consultar_datos():

    print("\nAUTORES Y SUS LIBROS")
    autores = Autor.query.all()

    for autor in autores:
        print(f"\nAutor: {autor.nombre}")
        for libro in autor.libros:
            print(f" - {libro.titulo}")

    print("\nGENEROS Y SUS LIBROS")
    generos = Genero.query.all()

    for genero in generos:
        print(f"\nGénero: {genero.nombre}")
        for libro in genero.libros:
            print(f" - {libro.titulo}")
    print("\n---------------------------------------")

# 4. Actualizar datos
def actualizar_datos():
    libro = Libro.query.first()
    if libro:
        print(f"\nActualizando el libro: {libro.titulo}")
        libro.titulo = "Título actualizado"
        db.session.commit()
        print(f"A: {libro.titulo}")

# 5. Eliminar datos
def eliminar_datos():
    autor = Autor.query.first()
    if autor:
        print(f"\nEliminando autor: {autor.nombre}")
        db.session.delete(autor)
        db.session.commit()
        print("Autor eliminado (sus libros también)")


# EJECUCIÓN
if __name__ == "__main__":
    with app.app_context():
        init_db()
        insertar_datos()
        consultar_datos()
        actualizar_datos()
        consultar_datos()
        eliminar_datos()
        consultar_datos()