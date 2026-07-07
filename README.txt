PROYECTO: ACME S.A. - Python + MySQL + POO + DAO + MVC

1. DESCRIPCIÓN
Este proyecto implementa el caso de ACME S.A. usando:
- Python
- MySQL
- Programación Orientada a Objetos
- Patrón DAO
- Patrón MVC

La carpeta modelos contiene las entidades:
- Cliente
- Categoria
- Producto
- Pedido
- DetallePedido

El código SQL está separado en la carpeta dao.
Las vistas están separadas en la carpeta vistas.
Los controladores están separados en la carpeta controladores.

2. ESTRUCTURA
acme_poo_dao_mvc/
│
├── main.py
├── script_bd_acme.sql
├── README.txt
│
├── bd/
│   └── conexion.py
│
├── modelos/
│   ├── categoria.py
│   ├── cliente.py
│   ├── producto.py
│   ├── pedido.py
│   └── detalledepedido.py
│
├── dao/
│   ├── categoria_dao.py
│   ├── cliente_dao.py
│   ├── producto_dao.py
│   └── pedido_dao.py
│
├── controladores/
│   ├── categoria_controlador.py
│   ├── cliente_controlador.py
│   ├── producto_controlador.py
│   └── pedido_controlador.py
│
└── vistas/
    ├── menu_principal.py
    ├── categoria_vista.py
    ├── cliente_vista.py
    ├── producto_vista.py
    └── pedido_vista.py

3. INSTALACIÓN DEL CONECTOR
Ejecutar en la terminal:

python -m pip install mysql-connector-python

4. CREAR BASE DE DATOS
Ejecutar en MySQL Workbench el archivo:

script_bd_acme.sql

5. CONFIGURAR CONEXIÓN
Abrir el archivo:

bd/conexion.py

Modificar si es necesario:

_HOST = "localhost"
_USER = "root"
_PASSWORD = "123456"
_DATABASE = "bd_acme_poo_dao_mvc"
_PORT = 3306

6. EJECUTAR EL PROGRAMA
Desde la carpeta del proyecto ejecutar:

python main.py

7. FLUJO DE USO RECOMENDADO
1. Registrar categorías.
2. Registrar productos asignados a categorías.
3. Registrar clientes.
4. Registrar pedidos con productos.
5. Consultar pedidos y detalles.

8. NOTA DIDÁCTICA
Las entidades no tienen código SQL.
El acceso a la base de datos se realiza desde los DAO.
La vista solo se encarga de leer y mostrar datos.
El controlador coordina entre vista, DAO y entidades.
