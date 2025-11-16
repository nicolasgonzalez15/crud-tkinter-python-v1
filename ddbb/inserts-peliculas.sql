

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



# Genero 7 registros de paises:
INSERT INTO Pais (ID, Nombre) VALUES (1, 'Estados Unidos');
INSERT INTO Pais (ID, Nombre) VALUES (2, 'España');
INSERT INTO Pais (ID, Nombre) VALUES (3, 'México');
INSERT INTO Pais (ID, Nombre) VALUES (4, 'Francia');
INSERT INTO Pais (ID, Nombre) VALUES (5, 'Japón');
INSERT INTO Pais (ID, Nombre) VALUES (6, 'Argentina');
INSERT INTO Pais (ID, Nombre) VALUES (7, 'Otro');


# Genero 15 registros de películas:
-- Película 1: ID es autoincremental
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais)
VALUES ('El Viaje de Chihiro', '0205', 'Hayao Miyazaki', 5, 5);

-- Película 2
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais)
VALUES ('Parásitos', '0212', 'Bong Joon-ho', 3, 2); -- Usando ID 2 (España) como ejemplo para un país no listado

-- Película 3
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais)
VALUES ('Inception', '0228', 'Christopher Nolan', 1, 1);

-- Película 4
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais)
VALUES ('El Laberinto del Fauno', '0158', 'Guillermo del Toro', 3, 3);

-- Película 5
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais)
VALUES ('Pulp Fiction', '0234', 'Quentin Tarantino', 3, 1);

-- Registros 6 a 15
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('Matrix', '0216', 'Lana Wachowski', 1, 1);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('El Secreto de sus Ojos', '0209', 'Juan José Campanella', 3, 6);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('Amélie', '0202', 'Jean-Pierre Jeunet', 2, 4);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('Pesadilla en la Calle Elm', '0131', 'Wes Craven', 4, 1);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('Coco', '0145', 'Lee Unkrich', 5, 3);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('Blade Runner 2049', '0244', 'Denis Villeneuve', 1, 1);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('La Casa de Papel (versión extendida)', '0230', 'Jesús Colmenar', 3, 2);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('Los Intocables', '0152', 'Olivier Nakache', 2, 4);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('Ringu (The Ring)', '0136', 'Hideo Nakata', 4, 5);
INSERT INTO Peliculas (Nombre, Duracion, Director, Genero, Pais) VALUES ('Toy Story', '0121', 'John Lasseter', 5, 1);