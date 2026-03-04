const CONFIG = {
    POLL_INTERVAL: 3000, // 3 segundos
    API_BASE_URL: '/api',
};


let activeTasks = new Map();
let completedTasks = [];
let historyTasks = [];


document.addEventListener('DOMContentLoaded', () => {
    console.log('🚀 Monitor de Tareas Maaji iniciado');

    // Primera carga
    fetchAllTasks();

    // Polling cada 3 segundos
    setInterval(fetchAllTasks, CONFIG.POLL_INTERVAL);
});

async function fetchAllTasks() {
    try {
        const response = await fetch(`${CONFIG.API_BASE_URL}/tasks/monitor/`);

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();

        // Actualizar estado
        updateActiveTasks(data.active_tasks || []);
        updateCompletedTasks(data.recent_completed || []);
        updateHistory(data.history || []);

    } catch (error) {
        console.error('❌ Error al obtener tareas:', error);
        showError('No se pudo conectar con el servidor');
    }
}


function updateActiveTasks(tasks) {
    const container = document.getElementById('active-tasks');

    if (!tasks || tasks.length === 0) {
        container.innerHTML = '<div class="empty-state"><p>No hay tareas activas en este momento</p></div>';
        return;
    }

    container.innerHTML = '';

    tasks.forEach(task => {
        const card = createTaskCard(task);
        container.appendChild(card);
    });
}


function updateCompletedTasks(tasks) {
    const container = document.getElementById('completed-tasks');

    if (!tasks || tasks.length === 0) {
        container.innerHTML = '<div class="empty-state"><p>No hay tareas completadas recientemente</p></div>';
        return;
    }

    container.innerHTML = '';

    tasks.slice(0, 5).forEach(task => {
        const card = createCompletedCard(task);
        container.appendChild(card);
    });
}


function updateHistory(tasks) {
    const tbody = document.getElementById('history-tbody');

    if (!tasks || tasks.length === 0) {
        tbody.innerHTML = '<tr><td colspan="6" class="empty-state">No hay historial disponible</td></tr>';
        return;
    }

    tbody.innerHTML = '';

    tasks.slice(0, 10).forEach(task => {
        const row = createHistoryRow(task);
        tbody.appendChild(row);
    });
}


function createTaskCard(task) {
    const card = document.createElement('div');
    card.className = 'task-card';

    const progress = task.progress || {};
    const current = progress.current || 0;
    const total = progress.total || 0;
    const percentage = total > 0 ? Math.round((current / total) * 100) : 0;

    const elapsed = task.elapsed_time || 0;

    card.innerHTML = `
        <div class="task-header">
            <h3 class="task-title">🔄 Recalculando Costos</h3>
            <span class="task-status">${task.state || 'PROGRESS'}</span>
        </div>
        <div class="task-info">
            <p><span class="task-label">Material:</span> ${task.material_code || 'N/A'}</p>
            <p><span class="task-label">Tiempo:</span> ${elapsed.toFixed(1)}s</p>
        </div>
        <div class="progress-container">
            <div class="progress-bar">
                <div class="progress-fill" style="width: ${percentage}%">
                    ${percentage}%
                </div>
            </div>
            <p class="progress-text">${current} / ${total} productos procesados</p>
        </div>
    `;

    return card;
}


function createCompletedCard(task) {
    const card = document.createElement('div');
    card.className = 'task-card completed';

    const completedAt = formatDateTime(task.completed_at);

    card.innerHTML = `
        <div class="task-header">
            <h3 class="task-title">✅ Tarea Completada</h3>
        </div>
        <div class="task-info">
            <p><span class="task-label">Material:</span> ${task.material_code || 'N/A'}</p>
            <p><span class="task-label">Productos:</span> ${task.total_products || 0}</p>
            <p><span class="task-label">Tiempo:</span> ${(task.duration || 0).toFixed(2)}s</p>
            <p><span class="task-label">Completada:</span> ${completedAt}</p>
        </div>
    `;

    return card;
}


function createHistoryRow(task) {
    const row = document.createElement('tr');

    const taskId = task.task_id ? task.task_id.substring(0, 8) : 'N/A';
    const material = task.material_code || 'N/A';
    const products = task.total_products || 0;
    const duration = (task.duration || 0).toFixed(2);
    const state = task.state || 'UNKNOWN';
    const date = formatDateTime(task.completed_at || task.started_at);

    const statusBadge = getStatusBadge(state);

    row.innerHTML = `
        <td>${taskId}</td>
        <td>${material}</td>
        <td>${products}</td>
        <td>${duration}s</td>
        <td>${statusBadge}</td>
        <td>${date}</td>
    `;

    return row;
}


function getStatusBadge(state) {
    const badges = {
        'SUCCESS': '<span class="status-badge success">✓ Éxito</span>',
        'FAILURE': '<span class="status-badge failed">✗ Error</span>',
        'PROGRESS': '<span class="status-badge pending">⏳ En Progreso</span>',
        'PENDING': '<span class="status-badge pending">⏳ Pendiente</span>',
    };

    return badges[state] || `<span class="status-badge">${state}</span>`;
}

function formatDateTime(dateString) {
    if (!dateString) return 'N/A';

    try {
        const date = new Date(dateString);
        return date.toLocaleString('es-CO', {
            year: 'numeric',
            month: '2-digit',
            day: '2-digit',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        });
    } catch (error) {
        return dateString;
    }
}

function showError(message) {
    console.error('❌ Error:', message);
}


function logDebug(message, data) {
    if (window.location.hostname === 'localhost') {
        console.log(`🔍 ${message}`, data);
    }
}