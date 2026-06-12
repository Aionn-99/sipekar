/* Main JavaScript */

// API Base URL
const API_BASE = '/consultation';

// Console helper
const log = (msg, data = null) => {
    console.log(`[SIPEKAR] ${msg}`, data || '');
};

// Error handler
const handleError = (error, message) => {
    console.error(message, error);
    alert(`Error: ${message}`);
};

// Local Storage helper
const storage = {
    set: (key, value) => {
        try {
            localStorage.setItem(`sipekar_${key}`, JSON.stringify(value));
        } catch (e) {
            log('Storage error:', e);
        }
    },
    get: (key) => {
        try {
            const item = localStorage.getItem(`sipekar_${key}`);
            return item ? JSON.parse(item) : null;
        } catch (e) {
            log('Storage error:', e);
            return null;
        }
    },
    remove: (key) => {
        try {
            localStorage.removeItem(`sipekar_${key}`);
        } catch (e) {
            log('Storage error:', e);
        }
    },
    clear: () => {
        try {
            Object.keys(localStorage).forEach(key => {
                if (key.startsWith('sipekar_')) {
                    localStorage.removeItem(key);
                }
            });
        } catch (e) {
            log('Storage error:', e);
        }
    }
};
