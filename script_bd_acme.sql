-- =====================================================
-- BASE DE DATOS: ACME S.A.
-- Proyecto: Python + MySQL + POO + DAO + MVC
-- =====================================================

DROP DATABASE IF EXISTS bd_acme_poo_dao_mvc;
CREATE DATABASE bd_acme_poo_dao_mvc;
USE bd_acme_poo_dao_mvc;

-- =====================================================
-- TABLA: cliente
-- Un cliente puede realizar muchos pedidos.
-- =====================================================
CREATE TABLE cliente (
    idcliente VARCHAR(10) PRIMARY KEY,
    apellidos VARCHAR(60) NOT NULL,
    nombres VARCHAR(60) NOT NULL,
    direccion VARCHAR(100) NOT NULL,
    telefono VARCHAR(20) NOT NULL
);

-- =====================================================
-- TABLA: categoria
-- Una categoría puede tener muchos productos.
-- =====================================================
CREATE TABLE categoria (
    idcategoria VARCHAR(10) PRIMARY KEY,
    descripcion VARCHAR(80) NOT NULL
);

-- =====================================================
-- TABLA: producto
-- Un producto pertenece a una categoría.
-- =====================================================
CREATE TABLE producto (
    idproducto VARCHAR(10) PRIMARY KEY,
    descripcion VARCHAR(100) NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    stock INT NOT NULL,
    idcategoria VARCHAR(10) NOT NULL,
    CONSTRAINT fk_producto_categoria
        FOREIGN KEY (idcategoria)
        REFERENCES categoria(idcategoria)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    CONSTRAINT chk_producto_precio
        CHECK (precio >= 0),
    CONSTRAINT chk_producto_stock
        CHECK (stock >= 0)
);

-- =====================================================
-- TABLA: pedido
-- Un pedido pertenece a un cliente.
-- =====================================================
CREATE TABLE pedido (
    idpedido VARCHAR(10) PRIMARY KEY,
    fecha DATE NOT NULL,
    idcliente VARCHAR(10) NOT NULL,
    CONSTRAINT fk_pedido_cliente
        FOREIGN KEY (idcliente)
        REFERENCES cliente(idcliente)
        ON UPDATE CASCADE
        ON DELETE RESTRICT
);

-- =====================================================
-- TABLA: detalle_pedido
-- Resuelve la relación muchos a muchos entre pedido y producto.
-- Un pedido puede tener muchos productos.
-- Un producto puede estar en muchos pedidos.
-- =====================================================
CREATE TABLE detalle_pedido (
    idpedido VARCHAR(10) NOT NULL,
    idproducto VARCHAR(10) NOT NULL,
    cantidad INT NOT NULL,
    precio DECIMAL(10,2) NOT NULL,
    PRIMARY KEY (idpedido, idproducto),
    CONSTRAINT fk_detalle_pedido
        FOREIGN KEY (idpedido)
        REFERENCES pedido(idpedido)
        ON UPDATE CASCADE
        ON DELETE CASCADE,
    CONSTRAINT fk_detalle_producto
        FOREIGN KEY (idproducto)
        REFERENCES producto(idproducto)
        ON UPDATE CASCADE
        ON DELETE RESTRICT,
    CONSTRAINT chk_detalle_cantidad
        CHECK (cantidad > 0),
    CONSTRAINT chk_detalle_precio
        CHECK (precio >= 0)
);

-- =====================================================
-- DATOS DE PRUEBA
-- =====================================================
INSERT INTO categoria (idcategoria, descripcion) VALUES
('CAT001', 'Computadoras'),
('CAT002', 'Accesorios'),
('CAT003', 'Impresoras'),
('CAT004', 'Monitores');

INSERT INTO producto (idproducto, descripcion, precio, stock, idcategoria) VALUES
('P001', 'Laptop Lenovo IdeaPad 3', 2500.00, 10, 'CAT001'),
('P002', 'Mouse inalámbrico Logitech', 85.00, 30, 'CAT002'),
('P003', 'Teclado mecánico Redragon', 180.00, 15, 'CAT002'),
('P004', 'Impresora Epson L3250', 780.00, 8, 'CAT003'),
('P005', 'Monitor Samsung 24 pulgadas', 620.00, 12, 'CAT004');

INSERT INTO cliente (idcliente, apellidos, nombres, direccion, telefono) VALUES
('C001', 'Torres', 'Luis', 'Av. América 123', '999888777'),
('C002', 'Rojas', 'Ana', 'Jr. Lima 456', '988777666'),
('C003', 'García', 'Carlos', 'Av. España 789', '977666555');

-- =====================================================
-- CONSULTAS DE VERIFICACIÓN
-- =====================================================
SELECT * FROM cliente;
SELECT * FROM categoria;
SELECT * FROM producto;
