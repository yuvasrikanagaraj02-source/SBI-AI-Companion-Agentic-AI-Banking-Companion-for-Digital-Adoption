// navigation.js - Global Navigation Helpers for SBI AI Companion

/**
 * Navigate to a specific page
 * @param {string} page - The page filename (e.g., 'dashboard.html')
 */
function goTo(page) {
    if (page) {
        window.location.href = page;
    }
}

/**
 * Update the bottom navigation to highlight the active tab
 * @param {string} page - The active tab key ('home', 'invest', 'pay', 'menu')
 */
function setActiveNav(page) {
    document.querySelectorAll('[data-nav]').forEach(el => {
        const isMatch = el.getAttribute('data-nav') === page;
        
        if (isMatch) {
            el.classList.remove('text-gray-500', 'hover:text-white');
            el.classList.add('text-teal-400', 'drop-shadow-[0_0_8px_rgba(20,184,166,0.4)]');
        } else {
            el.classList.add('text-gray-500', 'hover:text-white');
            el.classList.remove('text-teal-400', 'drop-shadow-[0_0_8px_rgba(20,184,166,0.4)]');
        }
    });
}

/**
 * Set and persist the selected user role for login routing
 * @param {string} role - The role key ('customer', 'rm', 'admin')
 */
function setActiveRole(role) {
    localStorage.setItem('selectedRole', role);
}

/**
 * Get the currently persisted user role
 * @returns {string} The role key ('customer', 'rm', 'admin')
 */
function getActiveRole() {
    return localStorage.getItem('selectedRole') || 'customer'; // Default to customer
}

/**
 * Show a simple toast notification
 * @param {string} message - The message to display
 */
function showToast(message) {
    // Check if toast container exists, if not create it
    let toastContainer = document.getElementById('toast-container');
    if (!toastContainer) {
        toastContainer = document.createElement('div');
        toastContainer.id = 'toast-container';
        toastContainer.className = 'fixed top-4 left-1/2 -translate-x-1/2 z-[100] flex flex-col gap-2 pointer-events-none';
        document.body.appendChild(toastContainer);
    }

    const toast = document.createElement('div');
    toast.className = 'px-4 py-2 bg-[#14B8A6]/90 backdrop-blur-md text-white text-xs font-bold rounded-full shadow-[0_4px_12px_rgba(20,184,166,0.3)] border border-white/20 transform transition-all duration-300 opacity-0 translate-y-[-20px]';
    toast.innerText = message;
    
    toastContainer.appendChild(toast);
    
    // Animate in
    setTimeout(() => {
        toast.classList.remove('opacity-0', 'translate-y-[-20px]');
        toast.classList.add('opacity-100', 'translate-y-0');
    }, 10);
    
    // Animate out and remove
    setTimeout(() => {
        toast.classList.remove('opacity-100', 'translate-y-0');
        toast.classList.add('opacity-0', 'translate-y-[-20px]');
        setTimeout(() => {
            toast.remove();
        }, 300);
    }, 3000);
}

/**
 * Navigate back safely. If there's history, go back. Otherwise go to fallback page.
 * @param {string} fallbackPage - The page to navigate to if no history exists.
 */
function safeBack(fallbackPage = 'dashboard.html') {
    if (window.history.length > 1 && document.referrer.includes(window.location.host)) {
        window.history.back();
    } else {
        goTo(fallbackPage);
    }
}

/**
 * Format page titles from filename dynamically.
 * @param {string} filename - The filename (without .html)
 * @returns {string} The formatted title
 */
function formatPageTitle(filename) {
    const mappings = {
        'rm-chat': 'RM AI Chat',
        'rm-ai': 'RM AI Assistant',
        'rm-dashboard': 'RM Dashboard',
        'dashboard-rm': 'RM Dashboard',
        'rm-customers': 'Customer Management',
        'rm-loan-approvals': 'Loan Approvals',
        'rm-investments': 'Investment Suggestions',
        'rm-meetings': 'Meeting Schedule',
        'rm-notifications': 'Notifications',
        'rm-profile': 'Profile',
        'rm-customer-details': 'Customer Details',
        'rm-search': 'Search',
        'rm-settings': 'Settings',
        'rm-priority-queue': 'Priority Queue',
        'rm-activity-history': 'Activity History',
        'customer-analytics': 'Customer Analytics',
        'risk-monitor': 'Risk Monitor',
        'report-export-admin': 'Reports & Export'
    };
    
    if (mappings[filename]) {
        return mappings[filename];
    }

    
    // Default fallback: Replace hyphens with spaces and capitalize words
    if (!filename) return 'Module';
    return filename.split('-').map(word => word.charAt(0).toUpperCase() + word.slice(1)).join(' ');
}

