from .conexiondb import Conneccion

def crear_tabla():
    conn = Conneccion()

    sql= '''
        CREATE TABLE IF NOT EXISTS Genero(
        ID INTEGER NOT NULL,
        Nombre VARCHAR(50),
        PRIMARY KEY (ID AUTOINCREMENT)
        );

        CREATE TABLE IF NOT EXISTS Pais(
        ID INTEGER NOT NULL,
        Nombre VARCHAR(50),
        PRIMARY KEY (ID AUTOINCREMENT)
        );

     CREATE TABLE IF NOT EXISTS Peliculas(
            ID INTEGER NOT NULL,
            Nombre VARCHAR(150),
            Duracion VARCHAR(4),
            Director VARCHAR(150),
            Genero INTEGER,
            Pais INTEGER,
            PRIMARY KEY (ID AUTOINCREMENT),
            FOREIGN KEY (Genero) REFERENCES Genero(ID)
            FOREIGN KEY (Pais) REFERENCES Pais(ID)
            );
    '''
    try:
        conn.cursor.executescript(sql)
        conn.cerrar_con()
    except:
        pass

class Peliculas():

    def __init__(self,nombre,duracion,director,genero,pais):
       self.nombre = nombre
       self.duracion = duracion
       self.director = director
       self.genero = genero
       self.pais = pais

    def __str__(self):
        return f'Pelicula[{self.nombre},{self.duracion},{self.director},{self.genero},{self.pais}]'
    
def guardar_peli(pelicula):
    conn = Conneccion()

    sql= f'''
        INSERT INTO Peliculas(Nombre,Duracion,Director,Genero,Pais)
        VALUES('{pelicula.nombre}','{pelicula.duracion}','{pelicula.director}','{pelicula.genero}','{pelicula.pais}');
'''
    try:
        conn.cursor.execute(sql)
        conn.cerrar_con()
    except:
        pass

def listar_peli(condicion = 'todas'):
    conn = Conneccion()
    listar_peliculas = []

    if condicion == 'todas':

        sql= f'''
            SELECT p.ID,p.Nombre,p.Duracion,p.Director,g.Nombre,pi.Nombre FROM Peliculas as p
            INNER JOIN Genero as g
            ON p.Genero = g.ID
            INNER JOIN Pais as pi
            ON p.Pais = pi.ID
    '''
    else:
        sql= f'''
            SELECT p.ID,p.Nombre,p.Duracion,p.Director, g.Nombre, pi.Nombre FROM Peliculas as p
            INNER JOIN Genero as g
            ON p.Genero = g.ID
            INNER JOIN Pais as pi
            ON p.Pais = pi.ID
            where g.ID = {condicion};
    '''
    try:
        conn.cursor.execute(sql)
        listar_peliculas = conn.cursor.fetchall()
        conn.cerrar_con()
        #print(listar_peliculas)
        return listar_peliculas
    except:
        pass

def listar_generos():
    conn = Conneccion()
    
    sql = 'SELECT id, nombre FROM Genero ORDER BY nombre;'
    
    try:
        conn.cursor.execute(sql)
        resultados = conn.cursor.fetchall()
        conn.cerrar_con()
        
        return resultados
        
    except Exception as e:
        print(f"Error al listar géneros: {e}")
        return []
    finally:
        if not conn:
            conn.cerrar_con()


def listar_paises():
    conn = Conneccion()
    
    sql = 'SELECT id, nombre FROM Pais ORDER BY nombre;'
    
    try:
        conn.cursor.execute(sql)
        resultados = conn.cursor.fetchall()
        conn.cerrar_con()
        
        return resultados
        
    except Exception as e:
        print(f"Error al listar paises: {e}")
        return []
    finally:
        if not conn:
            conn.cerrar_con()

def editar_peli(pelicula, id):
    conn = Conneccion()

    sql= f'''
        UPDATE Peliculas
        SET Nombre = '{pelicula.nombre}', Duracion = '{pelicula.duracion}', Director = '{pelicula.director}', Genero = '{pelicula.genero}', Pais = '{pelicula.pais}'
        WHERE ID = {id}
        ;
'''
    try:
        conn.cursor.execute(sql)
        conn.cerrar_con()
    except:
        pass

def borrar_peli(id):
    conn = Conneccion()

    sql= f'''
        DELETE FROM Peliculas
        WHERE ID = {id}
        ;
'''
    try:
        conn.cursor.execute(sql)
        conn.cerrar_con()
    except:
        pass