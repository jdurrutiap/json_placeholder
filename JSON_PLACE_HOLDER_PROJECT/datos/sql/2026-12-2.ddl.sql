USE PROYECTO_DOS;


CREATE TABLE geos(
    id INT AUTO_INCREMENT,
    lat DECIMAL(10,4) NOT NULL,
    lng DECIMAL(10,4) NOT NULL,
  
    CONSTRAINT pk_geos PRIMARY KEY (id)
) COMMENT = 'Tabla de Geolocalizaciones de Direcciones de JSON Place Holder';

CREATE TABLE addresses(
    id INT AUTO_INCREMENT,
    street VARCHAR(50) NOT NULL,
    suite VARCHAR(25) NOT NULL,
    city VARCHAR(50) NOT NULL,
    zipcode VARCHAR(20) NOT NULL,
    geo INT NOT NULL,

    CONSTRAINT pk_addresses PRIMARY KEY (id),
    CONSTRAINT fk_geos_addresses FOREIGN KEY (geo) REFERENCES geos(ID)
) COMMENT = 'Tabla de Direcciones de JSON Place Holder';

CREATE TABLE companies(
    id INT AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    catchPhrase VARCHAR(255) NOT NULL,
    bs TEXT NOT NULL,

    CONSTRAINT pk_companies PRIMARY KEY (id)
) COMMENT = 'Tabla de Compañias de Usuarios de JSON Place Holder'

CREATE TABLE users(
    id INT AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    username VARCHAR(25) NOT NULL,
    email VARCHAR(255) NOT NULL,
    address INT NOT NULL,
    phone VARCHAR(20) NOT NULL,
    website VARCHAR(2048) NOT NULL,
    company INTEGER NOT NULL,

    CONSTRAINT pk_users PRIMARY KEY (id),
    CONSTRAINT fk_users_addresses FOREIGN KEY (address) REFERENCES addresses(id),
    CONSTRAINT fk_users_companies FOREIGN KEY (company) REFERENCES companies(id)
) COMMENT = 'Tabla de Usuarios de JSON Place Holder';

USE PROYECTO_DOS;

CREATE TABLE posts(
    userId INT,
    id INT AUTO_INCREMENT,
    title TEXT NOT NULL,
    body TEXT NOT NULL,

    CONSTRAINT pk_posts PRIMARY KEY (id),
    CONSTRAINT fk_posts_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'Tabla de Posteos de los Usuarios de JSON Place Holder';

CREATE TABLE comments(
    postId INT,
    id INT AUTO_INCREMENT,
    name VARCHAR(50) NOT NULL,
    email VARCHAR(255) NOT NULL,
    body TEXT NOT NULL,

    CONSTRAINT pk_comments PRIMARY KEY (id),
    CONSTRAINT fk_comments_posts FOREIGN KEY (postId) REFERENCES posts(id)
) COMMENT = 'Tabla de Comentarios de los Posteos de los Usuarios de JSON Place Holder';

CREATE TABLE albums(
    userId INT,
    id INT AUTO_INCREMENT,
    title VARCHAR(50),

    CONSTRAINT pk_albums PRIMARY KEY (id),
    CONSTRAINT fk_albums_users FOREIGN KEY (userId) REFERENCES users(id) 
) COMMENT = 'Tabla de Albumnes de los usuarios de JSON Place Holder';

CREATE TABLE photos(
    albumId INT,
    id INT AUTO_INCREMENT,
    title VARCHAR(50) NOT NULL,
    url VARCHAR(2048) NOT NULL,
    thumbnaillUrl VARCHAR(2048) NOT NULL,

    CONSTRAINT pk_photos PRIMARY KEY (id),
    CONSTRAINT fk_photos_albums FOREIGN KEY (albumId) REFERENCES albums(id)
) COMMENT = 'Tabla de Fotos de los Albumes de los Usuarios de JSON Place Holder';

CREATE TABLE todos(
    userId INT,
    id INT AUTO_INCREMENT,
    tilte VARCHAR(50) NOT NULL,
    completed BOOLEAN NOT NULL DEFAULT FALSE,

    CONSTRAINT pk_todos PRIMARY KEY (id),
    CONSTRAINT fk_todos_users FOREIGN KEY (userId) REFERENCES users(id)
) COMMENT = 'TABLA DE QUE HACERES DE LOS USUARIOS DE JSON Place Holder';




 





