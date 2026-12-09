
// Dirección principal de nuestra API
const API_URL = "http://127.0.0.1:5000/tienda/api/v1";

// Nombre con el que guardaremos el token
const TOKEN_KEY = "token_tienda";

// Función para realizar peticiones AJAX
async function apiRequest(endpoint, metodo = "GET", datos = null) {

    const token = localStorage.getItem(TOKEN_KEY);

    const headers = {
        "Content-Type": "application/json"
    };

    // Agregar el token cuando exista
    if (token) {
        headers["Authorization"] = `Bearer ${token}`;
    }

    const opciones = {
        method: metodo,
        headers: headers
    };

    // Agregar los datos cuando sea necesario
    if (datos !== null) {
        opciones.body = JSON.stringify(datos);
    }

    const respuesta = await fetch(API_URL + endpoint, opciones);

    const resultado = await respuesta.json();

    if (!respuesta.ok) {
        throw new Error(resultado.error || resultado.mensaje || "Error en la petición");
    }

    return resultado;
}

// Función para iniciar sesión
async function loginAPI(username, password) {

    const resultado = await apiRequest(
        "/usuarios/login",
        "POST",
        {
            username: username,
            password: password
        }
    );

    // Guardar el token recibido
    localStorage.setItem(TOKEN_KEY, resultado.token);

    return resultado;
}

// Función para cerrar sesión
function eliminarToken() {
    localStorage.removeItem(TOKEN_KEY);
}
