// Manejar envío de formulario
// Configuración de Firebase
const firebaseConfig = {
    apiKey: "tu-api-key",
    authDomain: "tu-proyecto.firebaseapp.com",
    databaseURL: "https://petrokacademy-e0360-default-rtdb.firebaseio.com/Cursos/id_cursos_01",
    projectId: "tu-proyecto",
    storageBucket: "tu-proyecto.appspot.com",
    messagingSenderId: "tu-sender-id",
    appId: "tu-app-id",
};

// Inicializar Firebase
firebase.initializeApp(firebaseConfig);
const database = firebase.database();

// Referencia a la base de datos de cursos
const cursosRef = database.ref('cursos');

// Obtener los datos y mostrarlos en Cards
cursosRef.on('value', (snapshot) => {
    const cursosContainer = document.getElementById('cursos-container');
    cursosContainer.innerHTML = ''; // Limpiar contenido previo
    const cursos = snapshot.val();

    for (const id in cursos) {
        const curso = cursos[id];
        const card = document.createElement('div');
        card.classList.add('card');
        card.innerHTML = `
            <h3>${curso.nombre}</h3>
            <p>${curso.descripcion}</p>
            <button onclick="verDetalle('${id}')">Ver Detalle</button>
        `;
        cursosContainer.appendChild(card);
    }
});
function verDetalle(id) {
    cursosRef.child(id).once('value', (snapshot) => {
        const curso = snapshot.val();
        alert(`Detalles del Curso:
        Nombre: ${curso.nombre}
        Descripción: ${curso.descripcion}
        Duración: ${curso.duracion}`);
    });
}
