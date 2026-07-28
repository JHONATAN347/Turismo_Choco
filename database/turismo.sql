CREATE DATABASE turismo_choco;

USE turismo_choco;

CREATE TABLE usuarios(

id INT AUTO_INCREMENT PRIMARY KEY,

nombre VARCHAR(100) NOT NULL,

correo VARCHAR(100) UNIQUE NOT NULL,

password VARCHAR(255) NOT NULL,

rol ENUM('admin','usuario') DEFAULT 'usuario'

);

INSERT INTO usuarios(nombre,correo,password,rol)

VALUES

('Administrador','admin@choco.com','123456','admin');