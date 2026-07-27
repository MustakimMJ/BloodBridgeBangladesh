// Utility Functions

// API Helper
const API = {
    async request(endpoint, options = {}) {
        const url = `${endpoint}`;
        const config = {
            headers: {
                'Content-Type': 'application/json',
            },
            ...options
        };
        
        try {
            const response = await fetch(url, config);
            let data;
            try {
                data = await response.json();
            } catch {
                data = { success: false, message: 'Invalid server response' };
            }
            
            if (!response.ok) {
                return { success: false, message: data.message || 'API Error', ...data };
            }
            
            return data;
        } catch (error) {
            console.error('API Error:', error);
            throw error;
        }
    },
    
    get(endpoint) {
        return this.request(endpoint, { method: 'GET' });
    },
    
    post(endpoint, data) {
        return this.request(endpoint, {
            method: 'POST',
            body: JSON.stringify(data)
        });
    },
    
    put(endpoint, data) {
        return this.request(endpoint, {
            method: 'PUT',
            body: JSON.stringify(data)
        });
    },
    
    delete(endpoint) {
        return this.request(endpoint, { method: 'DELETE' });
    }
};

// Toast Notifications
class Toast {
    constructor() {
        this.container = document.querySelector('.toast-container') || this.createContainer();
    }
    
    createContainer() {
        const container = document.createElement('div');
        container.className = 'toast-container';
        document.body.appendChild(container);
        return container;
    }
    
    show(message, type = 'info', duration = 3000) {
        const toast = document.createElement('div');
        toast.className = `toast toast-${type}`;
        toast.innerHTML = `
            <span>${message}</span>
            <button onclick="this.parentElement.remove()" style="background: none; border: none; color: inherit; cursor: pointer; font-size: 18px; padding: 0;">×</button>
        `;
        
        this.container.appendChild(toast);
        
        if (duration > 0) {
            setTimeout(() => toast.remove(), duration);
        }
    }
    
    success(message) { this.show(message, 'success'); }
    error(message) { this.show(message, 'error'); }
    info(message) { this.show(message, 'info'); }
}

const toast = new Toast();

// Form Validation
const Validation = {
    email(email) {
        const regex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        return regex.test(email);
    },
    
    phone(phone) {
        const regex = /^(\+88)?01[0-9]{9}$/;
        return regex.test(phone);
    },
    
    password(password) {
        return password.length >= 6;
    },
    
    required(value) {
        return value && value.trim() !== '';
    },
    
    validateForm(form) {
        const inputs = form.querySelectorAll('input, select, textarea');
        let isValid = true;
        
        inputs.forEach(input => {
            if (!input.value && input.hasAttribute('required')) {
                isValid = false;
                input.style.borderColor = '#EF4444';
            } else {
                input.style.borderColor = '#E5E7EB';
            }
        });
        
        return isValid;
    }
};

// DOM Helpers
const DOM = {
    query(selector) {
        return document.querySelector(selector);
    },
    
    queryAll(selector) {
        return document.querySelectorAll(selector);
    },
    
    id(id) {
        return document.getElementById(id);
    },
    
    create(tag, className = '', html = '') {
        const el = document.createElement(tag);
        if (className) el.className = className;
        if (html) el.innerHTML = html;
        return el;
    },
    
    on(element, event, handler) {
        if (Array.isArray(element)) {
            element.forEach(el => el.addEventListener(event, handler));
        } else {
            element.addEventListener(event, handler);
        }
    },
    
    addClass(element, className) {
        if (Array.isArray(element)) {
            element.forEach(el => el.classList.add(className));
        } else {
            element.classList.add(className);
        }
    },
    
    removeClass(element, className) {
        if (Array.isArray(element)) {
            element.forEach(el => el.classList.remove(className));
        } else {
            element.classList.remove(className);
        }
    },
    
    toggleClass(element, className) {
        element.classList.toggle(className);
    },
    
    show(element) {
        element.style.display = '';
    },
    
    hide(element) {
        element.style.display = 'none';
    },
    
    html(element, content) {
        element.innerHTML = content;
    },
    
    text(element, content) {
        element.textContent = content;
    }
};

// Local Storage Helper
const Storage = {
    set(key, value) {
        localStorage.setItem(key, JSON.stringify(value));
    },
    
    get(key) {
        const value = localStorage.getItem(key);
        return value ? JSON.parse(value) : null;
    },
    
    remove(key) {
        localStorage.removeItem(key);
    },
    
    clear() {
        localStorage.clear();
    }
};

// Date Formatter
const DateFormatter = {
    format(date, format = 'DD/MM/YYYY') {
        const d = new Date(date);
        const day = String(d.getDate()).padStart(2, '0');
        const month = String(d.getMonth() + 1).padStart(2, '0');
        const year = d.getFullYear();
        
        return format
            .replace('DD', day)
            .replace('MM', month)
            .replace('YYYY', year);
    },
    
    formatTime(date) {
        const d = new Date(date);
        const hours = String(d.getHours()).padStart(2, '0');
        const minutes = String(d.getMinutes()).padStart(2, '0');
        return `${hours}:${minutes}`;
    },
    
    timeAgo(date) {
        const now = new Date();
        const seconds = Math.floor((now - new Date(date)) / 1000);
        
        let interval = seconds / 31536000;
        if (interval > 1) return Math.floor(interval) + ' years ago';
        
        interval = seconds / 2592000;
        if (interval > 1) return Math.floor(interval) + ' months ago';
        
        interval = seconds / 86400;
        if (interval > 1) return Math.floor(interval) + ' days ago';
        
        interval = seconds / 3600;
        if (interval > 1) return Math.floor(interval) + ' hours ago';
        
        interval = seconds / 60;
        if (interval > 1) return Math.floor(interval) + ' minutes ago';
        
        return Math.floor(seconds) + ' seconds ago';
    }
};

// String Utilities
const StringUtils = {
    capitalize(str) {
        return str.charAt(0).toUpperCase() + str.slice(1);
    },
    
    truncate(str, length) {
        return str.length > length ? str.substring(0, length) + '...' : str;
    },
    
    slugify(str) {
        return str.toLowerCase().replace(/[^\w-]+/g, '-').replace(/--+/g, '-');
    }
};

// User Authentication
const Auth = {
    setUser(user) {
        Storage.set('user', user);
    },
    
    getUser() {
        return Storage.get('user');
    },
    
    isLoggedIn() {
        return !!this.getUser();
    },
    
    logout() {
        Storage.remove('user');
        window.location.href = '/login';
    }
};

// Smooth Scroll
function smoothScroll(target) {
    const element = typeof target === 'string' ? document.querySelector(target) : target;
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}

// Debounce
function debounce(func, delay) {
    let timeout;
    return function(...args) {
        clearTimeout(timeout);
        timeout = setTimeout(() => func.apply(this, args), delay);
    };
}

// Throttle
function throttle(func, delay) {
    let lastCall = 0;
    return function(...args) {
        const now = new Date().getTime();
        if (now - lastCall >= delay) {
            lastCall = now;
            func.apply(this, args);
        }
    };
}

// Number Formatting
function formatNumber(num) {
    return new Intl.NumberFormat('en-US').format(num);
}

// Currency Formatting
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'BDT'
    }).format(amount);
}

// Wait/Sleep function
function wait(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

// Export for use in other files
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { API, Toast, Validation, DOM, Storage, DateFormatter, Auth };
}
