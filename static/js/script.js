// Career Platform JavaScript

document.addEventListener('DOMContentLoaded', function() {
    console.log('Career Platform loaded');
    
    // Initialize tooltips, modals, or other interactive elements
    initializeEventListeners();
});

function initializeEventListeners() {
    // Add form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(form => {
        form.addEventListener('submit', validateForm);
    });
    
    // Add smooth scrolling
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
}

function validateForm(e) {
    const inputs = this.querySelectorAll('input[required], textarea[required]');
    let isValid = true;
    
    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('error');
            isValid = false;
        } else {
            input.classList.remove('error');
        }
    });
    
    if (!isValid) {
        e.preventDefault();
    }
}

// Skills and interests formatting
function parseSkillsAndInterests() {
    const skillsTA = document.getElementById('skills');
    const interestsTA = document.getElementById('interests');
    
    if (skillsTA && interestsTA) {
        skillsTA.value = skillsTA.value
            .split(',')
            .map(s => s.trim())
            .filter(s => s)
            .join(', ');
        
        interestsTA.value = interestsTA.value
            .split(',')
            .map(i => i.trim())
            .filter(i => i)
            .join(', ');
    }
}

// Toggle menu for mobile
function toggleMenu() {
    const navMenu = document.querySelector('.nav-menu');
    if (navMenu) {
        navMenu.classList.toggle('active');
    }
}

// Format scores display
function formatScore(score) {
    return Math.round(score) + '%';
}

// Copy to clipboard
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        alert('Copied to clipboard!');
    });
}

// Local storage helpers
const Storage = {
    set: (key, value) => localStorage.setItem(key, JSON.stringify(value)),
    get: (key) => JSON.parse(localStorage.getItem(key) || 'null'),
    remove: (key) => localStorage.removeItem(key),
    clear: () => localStorage.clear()
};

// Quiz helpers
function selectQuizAnswer(questionId, answer) {
    const radioBtn = document.querySelector(`input[value="${answer}"]`);
    if (radioBtn) {
        radioBtn.checked = true;
    }
}

// Show notifications
function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.remove();
    }, 3000);
}

// Export functions for use in templates
window.CareerPlatform = {
    toggleMenu,
    selectQuizAnswer,
    showNotification,
    copyToClipboard,
    formatScore,
    Storage,
    parseSkillsAndInterests
};
