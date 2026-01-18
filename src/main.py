from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session
from Models.Condo import BaseModel, Condo
from uuid import uuid4

# Credentials to Connect to the DataBase
USER = "diemibas"
PASSWORD = "password"
HOST = "localhost"
DATABASE = "condo"

# La base de datos tiene que estar creada previamente en la imagen para que pueda funcionar (tengo que crear mi propia imagen de docker)
DATABASE_URL: str = f"postgresql://{USER}:{PASSWORD}@{HOST}:5432/{DATABASE}"


if __name__ == "__main__":
    print("Program Starting")

    try:
        engine = create_engine(DATABASE_URL)

        # Create All the tables if they don't exits 
        BaseModel.metadata.create_all(bind=engine)
        
        # Create a Sesion Object and bind it to the engine
        with Session(autoflush=False, autocommit=False, bind=engine) as db_session:
            print("Conexión Exitosa a la Base de Datos")
            
            print("Usando el ORM de SQLAlchemy")
            condo_sql = Condo(uuid4(), "Res. Kamila", "J-98765432-1", "Av Bolivar", "Lecheria", "Anzoategui", "kamila@gmail.com")

            # Insertando datos con SQL puro
            query = text("""
                INSERT INTO condo (id, name, rif, street, city, state, email)
                VALUES (:id, :name, :rif, :street, :city, :state, :email)
            """)
            db_session.execute(query, {
                "id": condo_sql.id,
                "name": condo_sql.name,
                "rif": condo_sql.rif,
                "street": condo_sql.street,
                "city": condo_sql.city,
                "state": condo_sql.state,
                "email": condo_sql.email
            }) 

            db_session.commit()  

            # Consultando datos con SQL puro
            query = text("SELECT * FROM condo WHERE id = :id")
            result = db_session.execute(query, {"id": condo_sql.id})
            print(result.all())
            

            print("Usando el ORM de SQLAlchemy")
            condo_orm = Condo(uuid4(), "Res. Vanessa", "J-12345678-9", "Av. Guzman Lander", "Barcelona", "Anzoategui", "vanessa@gmail.com")
            
            # Ejemplo de como se agrega datos con el ORM
            db_session.add(condo_orm)
            db_session.commit()

            # Ejemplo de como se consultan datos con el ORM
            result = db_session.query(Condo).filter(condo_orm.id == Condo.id).all()
            for condo in result:
                print(condo.name)
              
    except Exception as e:
        print(f"Error de Conexión a la Base de Datos: {e}")

