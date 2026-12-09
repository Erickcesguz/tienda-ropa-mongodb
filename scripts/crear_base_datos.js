
// Seleccionar la base de datos
const dbTienda = db.getSiblingDB("tienda_ropa");

// Crear las colecciones
const colecciones = [
    "usuarios",
    "marcas",
    "prendas",
    "ventas",
    "tokens"
];

colecciones.forEach(function (nombre) {

    if (!dbTienda.getCollectionNames().includes(nombre)) {
        dbTienda.createCollection(nombre);
        print("Colección creada: " + nombre);
    } else {
        print("La colección ya existe: " + nombre);
    }

});

print("Base de datos tienda_ropa preparada correctamente.");
