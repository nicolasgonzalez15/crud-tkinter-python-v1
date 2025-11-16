# CRUD TKinter con Python - V1
Proyecto de CRUD con TKinter y Python para curso Python intermedio de Tecno 3F

## Tecnologías utilizadas
* Python para construcción de Clases/Vistas
* TKinter para interfaz gráfica
* DB Browser - SQLite - Base de datos portable

## Estructura de carpetas

- **README.md**
- **main.py** (Archivo principal, donde se levanta los Marcos y Ventanas a utilizar)
- **ddbb/**
    - **peliculas.db** (Base de datos de películas, usada en el proyecto)
- **include/**
    - **menu.py** (Para crear barra de menú, en caso de utilizarse)
- **modelo/**   
    - **conexiondb.py** (Para crear conexión con base de datos)
    - **consultas_dao.py** (Para consultas contra la base de datos)
    - **generos_dao.py** (Para instanciar genero manager y manejar de manera fácil los géneros)
    - **paises_dao.py** (Para instanciar pais manager y manejar de manera fácil los paises)
- **vistas/**   
    - **vista.py** (Para crear interfaz gráfica y conectarla con archivos de raiz modelo/)

## Modelo de datos
- **Películas** (con 2 foreing keys a tablas Genero y Pais) (ID, Nombre, Duracion, Director, Genero (ID), Pais(ID))
- **Género** (ID, Nombre)
- **Pais** (ID, Nombre)
      
## Contacto
* Mail: nicolas.gonzalez15@gmail.com


