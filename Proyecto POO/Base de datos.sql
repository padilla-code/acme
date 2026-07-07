
CREATE DATABASE db_minimarket;
USE db_minimarket;

-- Tabla de Usuarios

CREATE TABLE usuario(
    id_usuario INT AUTO_INCREMENT PRIMARY KEY,
    usuario VARCHAR(30) NOT NULL UNIQUE,
    clave VARCHAR(100) NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    rol VARCHAR(30) NOT NULL,
    estado BOOLEAN DEFAULT TRUE
);

-- Tabla de Cliente

CREATE TABLE cliente(
    id_cliente INT AUTO_INCREMENT PRIMARY KEY,
    apellidos VARCHAR(100) NOT NULL,
    nombres VARCHAR(60) NOT NULL,
    dni CHAR(8) NOT NULL UNIQUE,
    telefono VARCHAR(15),
    direccion VARCHAR(150),
    estado BOOLEAN DEFAULT TRUE
);

-- Tabla de proveedor

CREATE TABLE proveedor(
    id_proveedor INT AUTO_INCREMENT PRIMARY KEY,
    razon_social VARCHAR(150) NOT NULL,
    ruc CHAR(11) NOT NULL UNIQUE,
    telefono VARCHAR(15),
    direccion VARCHAR(150),
    estado BOOLEAN DEFAULT TRUE
);

-- Tabla de Categoria

CREATE TABLE categoria(
    id_categoria INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(50) NOT NULL UNIQUE,
    descripcion VARCHAR(200),
    estado BOOLEAN DEFAULT TRUE
);

-- Tabla de Productos

CREATE TABLE producto(
    id_producto INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    stock INT NOT NULL,
    id_categoria INT NOT NULL,
    id_proveedor INT NOT NULL,
    estado BOOLEAN DEFAULT TRUE,

    CONSTRAINT fk_producto_categoria
    FOREIGN KEY(id_categoria)
    REFERENCES categoria(id_categoria),

    CONSTRAINT fk_producto_proveedor
    FOREIGN KEY(id_proveedor)
    REFERENCES proveedor(id_proveedor)
);

-- Tabla de ventas

CREATE TABLE venta(
    id_venta INT AUTO_INCREMENT PRIMARY KEY,
    fecha DATETIME DEFAULT CURRENT_TIMESTAMP,
    total DECIMAL(10,2) NOT NULL,

    id_cliente INT NOT NULL,
    id_usuario INT NOT NULL,

    CONSTRAINT fk_venta_cliente
    FOREIGN KEY(id_cliente)
    REFERENCES cliente(id_cliente),

    CONSTRAINT fk_venta_usuario
    FOREIGN KEY(id_usuario)
    REFERENCES usuario(id_usuario)
);

-- Tabla de Ventas

CREATE TABLE detalle_venta(
    id_detalle INT AUTO_INCREMENT PRIMARY KEY,

    id_venta INT NOT NULL,
    id_producto INT NOT NULL,

    cantidad INT NOT NULL,
    precio_unitario DECIMAL(10,2) NOT NULL,
    subtotal DECIMAL(10,2) NOT NULL,

    CONSTRAINT fk_detalle_venta
    FOREIGN KEY(id_venta)
    REFERENCES venta(id_venta)
    ON UPDATE CASCADE
    ON DELETE CASCADE,

    CONSTRAINT fk_detalle_producto
    FOREIGN KEY(id_producto)
    REFERENCES producto(id_producto)
    ON UPDATE CASCADE
    ON DELETE RESTRICT
);

-- =====================================================
-- DATOS DE PRUEBA
-- =====================================================

INSERT INTO usuario(usuario,clave,nombre,rol)
VALUES
('admin','123456','Administrador General','Administrador'),
('cajero1','123456','Luis Aranda','Cajero'),
('cajero2','123456','Sarahi Diaz','Cajero');

INSERT INTO cliente
(apellidos,nombres,dni,telefono,direccion)
VALUES
('Perez Gomez','Juan','72145698','987654321','Trujillo'),
('Lopez Ruiz','Maria','74125896','965874123','La Esperanza'),
('Torres Vega','Carlos','78541236','912345678','Florencia de Mora'),
('Ramirez Castro','Ana','75315987','923456789','El Porvenir'),
('Gonzales Silva','Pedro','74123698','934567891','Huanchaco');

INSERT INTO proveedor
(razon_social,ruc,telefono,direccion)
VALUES
('Distribuidora Norte SAC','20123456789','944555111','Trujillo'),
('Abarrotes del Peru SAC','20456789123','944555222','Lima'),
('Bebidas Trujillo EIRL','20567891234','944555333','Trujillo'),
('Limpieza Total SAC','20678912345','944555444','Chiclayo');

INSERT INTO categoria(nombre,descripcion)
VALUES
('Bebidas','Bebidas gaseosas y energizantes'),
('Abarrotes','Productos de primera necesidad'),
('Limpieza','Productos de limpieza'),
('Snacks','Galletas y golosinas'),
('Lacteos','Productos derivados de la leche');

INSERT INTO producto
(nombre,precio,stock,id_categoria,id_proveedor)
VALUES
('Coca Cola 500ml',3.50,100,1,3),
('Inca Kola 500ml',3.50,90,1,3),
('Arroz Costeño 1kg',5.20,80,2,2),
('Azucar Rubia 1kg',4.50,70,2,2),
('Detergente Bolivar',6.90,40,3,4),
('Lejia Sapolio 1L',4.20,50,3,4), 
('Oreo Clasica',2.50,120,4,1),
('Casino Vainilla',1.50,100,4,1),
('Leche Gloria Tarro',4.80,60,5,1),
('Yogurt Gloria 1L',7.50,30,5,1);

INSERT INTO venta
(fecha,total,id_cliente,id_usuario)
VALUES
('2026-06-20 10:00:00',12.00,1,2),
('2026-06-20 11:30:00',15.50,2,2),
('2026-06-21 09:15:00',18.40,3,3),
('2026-06-21 15:40:00',9.50,4,2);

INSERT INTO detalle_venta
(cantidad,precio_unitario,subtotal,id_venta,id_producto)
VALUES
(2,3.50,7.00,1,1),
(1,5.00,5.00,1,9),

(2,5.20,10.40,2,3),
(1,5.10,5.10,2,10),

(2,6.90,13.80,3,5),
(2,2.30,4.60,3,7),

(1,3.50,3.50,4,2),
(2,3.00,6.00,4,8);

-- =====================================================
-- CONSULTAS DE VERIFICACIÓN
-- =====================================================

SELECT * FROM usuario;
SELECT * FROM cliente;
SELECT * FROM proveedor;
SELECT * FROM categoria;
SELECT * FROM producto;
SELECT * FROM venta;
SELECT * FROM detalle_venta;
