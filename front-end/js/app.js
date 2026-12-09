
document.addEventListener("DOMContentLoaded", function () {

    // INICIAR SESIÓN
    const formulario = document.getElementById("formLogin");

    formulario.addEventListener("submit", async function (evento) {

        evento.preventDefault();

        const username = document.getElementById("username").value;
        const password = document.getElementById("password").value;
        const mensaje = document.getElementById("mensajeLogin");

        mensaje.textContent = "Iniciando sesión...";

        try {

            const resultado = await loginAPI(username, password);

            mensaje.textContent = resultado.mensaje;
            mensaje.style.color = "green";

            document.getElementById("login").style.display = "none";

            mostrarSeccion("inicio");

            alert("Bienvenido " + resultado.usuario);

        } catch (error) {

            mensaje.textContent = error.message;
            mensaje.style.color = "red";

        }

    });

});


// MOSTRAR SECCIONES DEL SISTEMA
function mostrarSeccion(nombre) {

    document.querySelectorAll(".seccion").forEach(function (seccion) {
        seccion.style.display = "none";
    });

    document.getElementById(nombre).style.display = "block";

    if (nombre === "prendas") {
        cargarPrendas();
    }

    if (nombre === "reportes") {
        cargarReportes();
    }

}


// CERRAR SESIÓN
function cerrarSesion() {

    eliminarToken();

    document.getElementById("login").style.display = "flex";

    document.querySelectorAll(".seccion").forEach(function (seccion) {
        seccion.style.display = "none";
    });

    document.getElementById("formLogin").reset();

    document.getElementById("mensajeLogin").textContent = "";

}


// EVITAR QUE LOS DATOS SE INTERPRETEN COMO HTML
function escaparHTML(valor) {

    return String(valor ?? "").replace(/[&<>"']/g, function (caracter) {

        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        }[caracter];

    });

}


// ==========================================
// ADMINISTRACIÓN DE PRENDAS
// ==========================================


// CONSULTAR TODAS LAS PRENDAS
async function cargarPrendas() {

    const tabla = document.getElementById("tablaPrendas");

    tabla.innerHTML = `
        <tr>
            <td colspan="6">Cargando prendas...</td>
        </tr>
    `;

    try {

        const prendas = await apiRequest("/prendas/");

        tabla.innerHTML = "";

        if (prendas.length === 0) {

            tabla.innerHTML = `
                <tr>
                    <td colspan="6">No hay prendas registradas.</td>
                </tr>
            `;

            return;
        }

        prendas.forEach(function (prenda) {

            const id = prenda._id || prenda.id;

            tabla.innerHTML += `
                <tr>
                    <td>${escaparHTML(prenda.nombre)}</td>
                    <td>${escaparHTML(prenda.marca)}</td>
                    <td>${escaparHTML(prenda.talla)}</td>
                    <td>₡${escaparHTML(prenda.precio)}</td>
                    <td>${escaparHTML(prenda.cantidad_stock)}</td>
                    <td>
                        <button class="btn btn-warning btn-sm"
                            onclick="editarPrenda('${escaparHTML(id)}')">
                            Editar
                        </button>

                        <button class="btn btn-danger btn-sm"
                            onclick="eliminarPrenda('${escaparHTML(id)}')">
                            Eliminar
                        </button>
                    </td>
                </tr>
            `;

        });

    } catch (error) {

        tabla.innerHTML = `
            <tr>
                <td colspan="6">Error: ${escaparHTML(error.message)}</td>
            </tr>
        `;

    }

}


// MOSTRAR FORMULARIO PARA AGREGAR PRENDA
function mostrarFormulario() {

    const contenedor = document.getElementById("formularioPrenda");

    contenedor.innerHTML = `
        <div class="card p-3 mb-3">

            <h4>Agregar nueva prenda</h4>

            <form id="formPrenda">

                <input type="text"
                    id="nombrePrenda"
                    class="form-control"
                    placeholder="Nombre de la prenda"
                    required>

                <input type="text"
                    id="marcaPrenda"
                    class="form-control"
                    placeholder="Marca"
                    required>

                <input type="text"
                    id="tallaPrenda"
                    class="form-control"
                    placeholder="Talla"
                    required>

                <input type="number"
                    id="precioPrenda"
                    class="form-control"
                    placeholder="Precio"
                    min="0"
                    step="0.01"
                    required>

                <input type="number"
                    id="stockPrenda"
                    class="form-control"
                    placeholder="Cantidad en stock"
                    min="0"
                    required>

                <button type="submit" class="btn btn-success mt-2">
                    Guardar prenda
                </button>

                <button type="button"
                    class="btn btn-secondary mt-2"
                    onclick="cancelarFormulario()">
                    Cancelar
                </button>

            </form>

        </div>
    `;

    document.getElementById("formPrenda").addEventListener("submit", crearPrenda);

}


// CREAR UNA PRENDA
async function crearPrenda(evento) {

    evento.preventDefault();

    const datos = {

        nombre: document.getElementById("nombrePrenda").value,
        marca: document.getElementById("marcaPrenda").value,
        talla: document.getElementById("tallaPrenda").value,
        precio: Number(document.getElementById("precioPrenda").value),
        cantidad_stock: Number(document.getElementById("stockPrenda").value)

    };

    try {

        const resultado = await apiRequest("/prendas/", "POST", datos);

        alert(resultado.mensaje);

        cancelarFormulario();

        cargarPrendas();

    } catch (error) {

        alert("Error al crear la prenda: " + error.message);

    }

}


// CONSULTAR UNA PRENDA PARA EDITARLA
async function editarPrenda(id) {

    try {

        const prenda = await apiRequest("/prendas/" + id);

        const contenedor = document.getElementById("formularioPrenda");

        contenedor.innerHTML = `
            <div class="card p-3 mb-3">

                <h4>Modificar prenda</h4>

                <form id="formEditar">

                    <input type="text"
                        id="nombrePrenda"
                        class="form-control"
                        value="${escaparHTML(prenda.nombre)}"
                        required>

                    <input type="text"
                        id="marcaPrenda"
                        class="form-control"
                        value="${escaparHTML(prenda.marca)}"
                        required>

                    <input type="text"
                        id="tallaPrenda"
                        class="form-control"
                        value="${escaparHTML(prenda.talla)}"
                        required>

                    <input type="number"
                        id="precioPrenda"
                        class="form-control"
                        value="${escaparHTML(prenda.precio)}"
                        min="0"
                        step="0.01"
                        required>

                    <input type="number"
                        id="stockPrenda"
                        class="form-control"
                        value="${escaparHTML(prenda.cantidad_stock)}"
                        min="0"
                        required>

                    <button type="submit" class="btn btn-primary mt-2">
                        Actualizar prenda
                    </button>

                    <button type="button"
                        class="btn btn-secondary mt-2"
                        onclick="cancelarFormulario()">
                        Cancelar
                    </button>

                </form>

            </div>
        `;

        document.getElementById("formEditar").addEventListener("submit", function (evento) {

            actualizarPrenda(evento, id);

        });

    } catch (error) {

        alert("Error al consultar la prenda: " + error.message);

    }

}


// ACTUALIZAR UNA PRENDA
async function actualizarPrenda(evento, id) {

    evento.preventDefault();

    const datos = {

        nombre: document.getElementById("nombrePrenda").value,
        marca: document.getElementById("marcaPrenda").value,
        talla: document.getElementById("tallaPrenda").value,
        precio: Number(document.getElementById("precioPrenda").value),
        cantidad_stock: Number(document.getElementById("stockPrenda").value)

    };

    try {

        const resultado = await apiRequest("/prendas/" + id, "PUT", datos);

        alert(resultado.mensaje);

        cancelarFormulario();

        cargarPrendas();

    } catch (error) {

        alert("Error al actualizar: " + error.message);

    }

}


// ELIMINAR UNA PRENDA
async function eliminarPrenda(id) {

    const confirmar = confirm("¿Está seguro de eliminar esta prenda?");

    if (!confirmar) {
        return;
    }

    try {

        const resultado = await apiRequest("/prendas/" + id, "DELETE");

        alert(resultado.mensaje);

        cargarPrendas();

    } catch (error) {

        alert("Error al eliminar: " + error.message);

    }

}


// CANCELAR FORMULARIO
function cancelarFormulario() {

    document.getElementById("formularioPrenda").innerHTML = "";

}


// ==========================================
// REPORTES DE VENTAS
// ==========================================


// CARGAR LOS TRES REPORTES
async function cargarReportes() {

    cargarReporteMarcas();

    cargarReportePrendas();

    cargarReporteTopMarcas();

}


// REPORTE 1: MARCAS CON VENTAS
async function cargarReporteMarcas() {

    const tabla = document.getElementById("reporteMarcas");

    tabla.innerHTML = `
        <tr>
            <td>Cargando información...</td>
        </tr>
    `;

    try {

        const datos = await apiRequest("/ventas/reportes/marcas-con-ventas");

        tabla.innerHTML = `
            <thead>
                <tr>
                    <th>Marca</th>
                    <th>País de origen</th>
                </tr>
            </thead>

            <tbody>
                ${datos.map(function (marca) {

                    return `
                        <tr>
                            <td>${escaparHTML(marca.nombre)}</td>
                            <td>${escaparHTML(marca.pais_origen || "No disponible")}</td>
                        </tr>
                    `;

                }).join("")}
            </tbody>
        `;

        if (datos.length === 0) {

            tabla.innerHTML = `
                <tr>
                    <td>No hay marcas con ventas registradas.</td>
                </tr>
            `;

        }

    } catch (error) {

        tabla.innerHTML = `
            <tr>
                <td>Error: ${escaparHTML(error.message)}</td>
            </tr>
        `;

    }

}


// REPORTE 2: PRENDAS VENDIDAS Y STOCK RESTANTE
async function cargarReportePrendas() {

    const tabla = document.getElementById("reportePrendas");

    tabla.innerHTML = `
        <tr>
            <td>Cargando información...</td>
        </tr>
    `;

    try {

        const datos = await apiRequest("/ventas/reportes/prendas-vendidas-stock");

        tabla.innerHTML = `
            <thead>
                <tr>
                    <th>Prenda</th>
                    <th>Cantidad vendida</th>
                    <th>Stock restante</th>
                </tr>
            </thead>

            <tbody>
                ${datos.map(function (prenda) {

                    return `
                        <tr>
                            <td>${escaparHTML(prenda.nombre)}</td>
                            <td>${escaparHTML(prenda.cantidad_vendida)}</td>
                            <td>${escaparHTML(prenda.stock_restante)}</td>
                        </tr>
                    `;

                }).join("")}
            </tbody>
        `;

        if (datos.length === 0) {

            tabla.innerHTML = `
                <tr>
                    <td>No hay prendas vendidas.</td>
                </tr>
            `;

        }

    } catch (error) {

        tabla.innerHTML = `
            <tr>
                <td>Error: ${escaparHTML(error.message)}</td>
            </tr>
        `;

    }

}



// REPORTE 3: TOP 5 MARCAS MÁS VENDIDAS
async function cargarReporteTopMarcas() {

    const tabla = document.getElementById("reporteTopMarcas");

    tabla.innerHTML = `
        <tr>
            <td colspan="2">Cargando información...</td>
        </tr>
    `;

    try {

        const datos = await apiRequest("/ventas/reportes/top-5-marcas");

        if (datos.length === 0) {

            tabla.innerHTML = `
                <tr>
                    <td colspan="2">No hay marcas con ventas registradas.</td>
                </tr>
            `;

            return;
        }

        tabla.innerHTML = `
            <thead>
                <tr>
                    <th>Marca</th>
                    <th>Cantidad vendida</th>
                </tr>
            </thead>

            <tbody>
                ${datos.map(function (marca) {

                    return `
                        <tr>
                            <td>${escaparHTML(marca.marca)}</td>
                            <td>${escaparHTML(marca.cantidad_vendida)}</td>
                        </tr>
                    `;

                }).join("")}
            </tbody>
        `;

    } catch (error) {

        tabla.innerHTML = `
            <tr>
                <td colspan="2">Error: ${escaparHTML(error.message)}</td>
            </tr>
        `;

    }

}

