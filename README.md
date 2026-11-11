# Sistema online para Tienda de Ropa

Este proyecto consiste en la creación de una base de datos no relacional con MongoDB para una tienda de ropa, permitiendo la gestión de usuarios, marcas, prendas y ventas. El sistema completo ofrece operaciones básicas como inserción, actualización, eliminación y consultas avanzadas para el control de inventario y reportes de ventas.

## 📚 Colecciones y Ejemplos

### 👤 Usuarios
```json
{
  "username": "carlos23",
  "email": "carlos@example.com",
  "password": "segura123",
  "rol": "cliente",
  "fecha_creacion": "2025-05-25T00:00:00.000Z"
}
```
### 🏷️ Marcas
```json
{
  "nombre": "Nike",
  "pais_origen": "Estados Unidos",
  "sitio_web": "[https://www.nike.com](https://www.nike.com)"
}
```
### 👕 Prendas
```json
{
  "nombre": "Camiseta Deportiva",
  "marca": "Nike",
  "talla": "M",
  "precio": 25.5,
  "cantidad_stock": 45
}
```
### 🧾 Ventas
```json
{
  "prenda": {
    "nombre": "Camiseta Deportiva"
  },
  "fecha_venta": "2025-05-30T00:00:00.000Z",
  "cantidad": 2,
  "total": 51.0,
  "usuario": {
    "username": "carlos23"
  }
}
```
### 👥 Integrante del Proyecto
### Erick Cespesdes Guzman


## 🔗 Endpoints de la API – Tienda de Ropa
### 👤 Endpoints de la API – Usuarios

#### 1. Obtener todos los usuarios
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/usuarios

Obtiene una lista de todos los usuarios registrados en el sistema. Por seguridad, no muestra las contraseñas.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/usuarios](http://127.0.0.1:5000/tienda/api/v1/usuarios)

Ejemplo de respuesta:

```json
[
  {
    "_id": "ID_DEL_USUARIO",
    "username": "usuario_prueba",
    "email": "prueba@correo.com",
    "rol": "Cliente",
    "fecha_creacion": "2026-11-11T10:00:00"
  }
]
```
#### 2. Obtener un usuario por ID
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/usuarios/{id}

Obtiene la información de un usuario específico utilizando su ID.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/usuarios/ID_DEL_USUARIO](http://127.0.0.1:5000/tienda/api/v1/usuarios/ID_DEL_USUARIO)
Ejemplo de respuesta:

```json
{
  "_id": "ID_DEL_USUARIO",
  "username": "usuario_prueba",
  "email": "prueba@correo.com",
  "rol": "Cliente",
  "fecha_creacion": "2026-11-11T10:00:00"
}
```
#### 3. Insertar un nuevo usuario
Método: POST

Endpoint: http://127.0.0.1:5000/tienda/api/v1/usuarios

Registra un nuevo usuario en la base de datos.

HTTP
POST [http://127.0.0.1:5000/tienda/api/v1/usuarios](http://127.0.0.1:5000/tienda/api/v1/usuarios)
Cuerpo de la petición (JSON):

```json
{
  "username": "nuevo_usuario",
  "email": "nuevo@correo.com",
  "password": "123456",
  "rol": "Cliente"
}
Ejemplo de respuesta:

```json
{
  "mensaje": "Usuario creado exitosamente"
}
```
#### 4. Actualizar un usuario por ID
Método: PUT

Endpoint: http://127.0.0.1:5000/tienda/api/v1/usuarios/{id}

Actualiza la información de un usuario específico.

HTTP
PUT [http://127.0.0.1:5000/tienda/api/v1/usuarios/ID_DEL_USUARIO](http://127.0.0.1:5000/tienda/api/v1/usuarios/ID_DEL_USUARIO)
Cuerpo de la petición (JSON):

```json
{
  "username": "usuario_actualizado",
  "email": "actualizado@correo.com",
  "rol": "Administrador"
}
```
Ejemplo de respuesta:

```json
{
  "mensaje": "Usuario actualizado exitosamente"
}
```
#### 5. Eliminar un usuario por ID
Método: DELETE

Endpoint: http://127.0.0.1:5000/tienda/api/v1/usuarios/{id}

Elimina un usuario específico de la base de datos.

HTTP
DELETE [http://127.0.0.1:5000/tienda/api/v1/usuarios/ID_DEL_USUARIO](http://127.0.0.1:5000/tienda/api/v1/usuarios/ID_DEL_USUARIO)
Ejemplo de respuesta:

```json
{
  "mensaje": "Usuario eliminado exitosamente"
}
```
## 🏷️ Endpoints de la API – Marcas
#### 1. Obtener todas las marcas
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/marcas

Obtiene una lista de todas las marcas registradas en la tienda.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/marcas](http://127.0.0.1:5000/tienda/api/v1/marcas)
Ejemplo de respuesta:

```json
[
  {
    "_id": "ID_DE_LA_MARCA",
    "nombre": "Nike",
    "pais_origen": "Estados Unidos",
    "sitio_web": "[https://www.nike.com](https://www.nike.com)"
  }
]
```
#### 2. Obtener una marca por ID
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/marcas/{id}

Obtiene la información de una marca específica utilizando su ID.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/marcas/ID_DE_LA_MARCA](http://127.0.0.1:5000/tienda/api/v1/marcas/ID_DE_LA_MARCA)
Ejemplo de respuesta:

```json
{
  "_id": "ID_DE_LA_MARCA",
  "nombre": "Nike",
  "pais_origen": "Estados Unidos",
  "sitio_web": "[https://www.nike.com](https://www.nike.com)"
}
```
#### 3. Insertar una nueva marca
Método: POST

Endpoint: http://127.0.0.1:5000/tienda/api/v1/marcas

Registra una nueva marca en la base de datos.

HTTP
POST [http://127.0.0.1:5000/tienda/api/v1/marcas](http://127.0.0.1:5000/tienda/api/v1/marcas)
Cuerpo de la petición (JSON):

```json
{
  "nombre": "Adidas",
  "pais_origen": "Alemania",
  "sitio_web": "[https://www.adidas.com](https://www.adidas.com)"
}
```
Ejemplo de respuesta:

```json
{
  "mensaje": "Marca creada exitosamente"
}
```
#### 4. Actualizar una marca por ID
Método: PUT

Endpoint: http://127.0.0.1:5000/tienda/api/v1/marcas/{id}

Actualiza la información de una marca específica.

HTTP
PUT [http://127.0.0.1:5000/tienda/api/v1/marcas/ID_DE_LA_MARCA](http://127.0.0.1:5000/tienda/api/v1/marcas/ID_DE_LA_MARCA)
Cuerpo de la petición (JSON):

```json
{
  "nombre": "Adidas Originals",
  "pais_origen": "Alemania",
  "sitio_web": "[https://www.adidas.com](https://www.adidas.com)"
}
```
Ejemplo de respuesta:

```json
{
  "mensaje": "Marca actualizada exitosamente"
}
```
#### 5. Eliminar una marca por ID
Método: DELETE

Endpoint: http://127.0.0.1:5000/tienda/api/v1/marcas/{id}

Elimina una marca específica de la base de datos.

HTTP
DELETE [http://127.0.0.1:5000/tienda/api/v1/marcas/ID_DE_LA_MARCA](http://127.0.0.1:5000/tienda/api/v1/marcas/ID_DE_LA_MARCA)
Ejemplo de respuesta:

```json
{
  "mensaje": "Marca eliminada exitosamente"
}
```
## 👕 Endpoints de la API – Prendas
#### 1. Obtener todas las prendas
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/prendas

Obtiene una lista de todas las prendas disponibles en la tienda.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/prendas](http://127.0.0.1:5000/tienda/api/v1/prendas)
Ejemplo de respuesta:

```json
[
  {
    "_id": "ID_DE_LA_PRENDA",
    "nombre": "Camisa deportiva",
    "marca": "Nike",
    "talla": "M",
    "precio": 12000,
    "cantidad_stock": 15
  }
]
```
#### 2. Obtener una prenda por ID
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/prendas/{id}

Obtiene la información de una prenda específica utilizando su ID.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/prendas/ID_DE_LA_PRENDA](http://127.0.0.1:5000/tienda/api/v1/prendas/ID_DE_LA_PRENDA)
Ejemplo de respuesta:

```json
{
  "_id": "ID_DE_LA_PRENDA",
  "nombre": "Camisa deportiva",
  "marca": "Nike",
  "talla": "M",
  "precio": 12000,
  "cantidad_stock": 15
}
```
#### 3. Insertar una nueva prenda
Método: POST

Endpoint: http://127.0.0.1:5000/tienda/api/v1/prendas

Registra una nueva prenda en la base de datos.

HTTP
POST [http://127.0.0.1:5000/tienda/api/v1/prendas](http://127.0.0.1:5000/tienda/api/v1/prendas)
Cuerpo de la petición (JSON):

```json
{
  "nombre": "Pantalón deportivo",
  "marca": "Adidas",
  "talla": "L",
  "precio": 18000,
  "cantidad_stock": 20
}
```
Ejemplo de respuesta:

```json
{
  "mensaje": "Prenda creada exitosamente"
}
```
#### 4. Actualizar una prenda por ID
Método: PUT

Endpoint: http://127.0.0.1:5000/tienda/api/v1/prendas/{id}

Actualiza la información de una prenda específica.

HTTP
PUT [http://127.0.0.1:5000/tienda/api/v1/prendas/ID_DE_LA_PRENDA](http://127.0.0.1:5000/tienda/api/v1/prendas/ID_DE_LA_PRENDA)
Cuerpo de la petición (JSON):

```json
{
  "nombre": "Pantalón deportivo actualizado",
  "marca": "Adidas",
  "talla": "L",
  "precio": 20000,
  "cantidad_stock": 18
}
```
Ejemplo de respuesta:

```json
{
  "mensaje": "Prenda actualizada exitosamente"
}
```
#### 5. Eliminar una prenda por ID
Método: DELETE

Endpoint: http://127.0.0.1:5000/tienda/api/v1/prendas/{id}

Elimina una prenda específica de la base de datos.

HTTP
DELETE [http://127.0.0.1:5000/tienda/api/v1/prendas/ID_DE_LA_PRENDA](http://127.0.0.1:5000/tienda/api/v1/prendas/ID_DE_LA_PRENDA)
Ejemplo de respuesta:

```json
{
  "mensaje": "Prenda eliminada exitosamente"
}
```
## 🛒 Endpoints de la API – Ventas
#### 1. Obtener todas las ventas
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/ventas

Obtiene una lista de todas las ventas registradas en la tienda.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/ventas](http://127.0.0.1:5000/tienda/api/v1/ventas)
Ejemplo de respuesta:

```json
[
  {
    "_id": "ID_DE_LA_VENTA",
    "prenda": {
      "nombre": "Camisa deportiva"
    },
    "fecha_venta": "2025-05-30",
    "cantidad": 2,
    "total": 24000,
    "usuario": {
      "username": "usuario_prueba"
    }
  }
]
```
#### 2. Obtener una venta por ID
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/ventas/{id}

Obtiene la información de una venta específica utilizando su ID.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/ventas/ID_DE_LA_VENTA](http://127.0.0.1:5000/tienda/api/v1/ventas/ID_DE_LA_VENTA)
Ejemplo de respuesta:

```json
{
  "_id": "ID_DE_LA_VENTA",
  "prenda": {
    "nombre": "Camisa deportiva"
  },
  "fecha_venta": "2025-05-30",
  "cantidad": 2,
  "total": 24000,
  "usuario": {
    "username": "usuario_prueba"
  }
}
```
#### 3. Insertar una nueva venta
Método: POST

Endpoint: http://127.0.0.1:5000/tienda/api/v1/ventas

Registra una nueva venta en la base de datos.

HTTP
POST [http://127.0.0.1:5000/tienda/api/v1/ventas](http://127.0.0.1:5000/tienda/api/v1/ventas)
Cuerpo de la petición (JSON):

```json
{
  "prenda": {
    "nombre": "Camisa deportiva"
  },
  "fecha_venta": "2025-05-30",
  "cantidad": 2,
  "total": 24000,
  "usuario": {
    "username": "usuario_prueba"
  }
}
```
Ejemplo de respuesta:

```json
{
  "mensaje": "Venta creada exitosamente"
}
```
#### 4. Actualizar una venta por ID
Método: PUT

Endpoint: http://127.0.0.1:5000/tienda/api/v1/ventas/{id}

Actualiza la información de una venta específica.

HTTP
PUT [http://127.0.0.1:5000/tienda/api/v1/ventas/ID_DE_LA_VENTA](http://127.0.0.1:5000/tienda/api/v1/ventas/ID_DE_LA_VENTA)
Cuerpo de la petición (JSON):

```json
{
  "prenda": {
    "nombre": "Camisa deportiva"
  },
  "fecha_venta": "2025-05-30",
  "cantidad": 3,
  "total": 36000,
  "usuario": {
    "username": "usuario_prueba"
  }
}
```
Ejemplo de respuesta:

```json
{
  "mensaje": "Venta actualizada exitosamente"
}
```
#### 5. Eliminar una venta por ID
Método: DELETE

Endpoint: http://127.0.0.1:5000/tienda/api/v1/ventas/{id}

Elimina una venta específica de la base de datos.

HTTP
DELETE [http://127.0.0.1:5000/tienda/api/v1/ventas/ID_DE_LA_VENTA](http://127.0.0.1:5000/tienda/api/v1/ventas/ID_DE_LA_VENTA)
Ejemplo de respuesta:

```json
{
  "mensaje": "Venta eliminada exitosamente"
}
```
## 📊 Endpoints de la API – Reportes
#### 1. Obtener las marcas que tienen ventas
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/marcas-con-ventas

Obtiene las marcas que tienen al menos una venta registrada en la tienda.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/marcas-con-ventas](http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/marcas-con-ventas)
Ejemplo de respuesta:

```json
[
  {
    "nombre": "Nike",
    "pais_origen": "Estados Unidos",
    "sitio_web": "[https://www.nike.com](https://www.nike.com)"
  }
]
```
#### 2. Obtener las prendas vendidas y el stock restante
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/prendas-vendidas-stock

Muestra la cantidad de unidades vendidas por prenda y el stock que permanece disponible.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/prendas-vendidas-stock](http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/prendas-vendidas-stock)
Ejemplo de respuesta:

```json
[
  {
    "nombre": "Camisa deportiva",
    "cantidad_vendida": 5,
    "stock_restante": 15
  }
]
```
#### 3. Obtener las cinco marcas más vendidas
Método: GET

Endpoint: http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/top-5-marcas

Obtiene las cinco marcas con mayor cantidad de prendas vendidas, ordenadas de mayor a menor.

HTTP
GET [http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/top-5-marcas](http://127.0.0.1:5000/tienda/api/v1/ventas/reportes/top-5-marcas)
Ejemplo de respuesta:

```json
[
  {
    "marca": "Nike",
    "cantidad_vendida": 15
  },
  {
    "marca": "Adidas",
    "cantidad_vendida": 10
  }
]
```