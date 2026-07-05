// theme.js - Global Theme Manager for SBI AI Companion

const lightThemeCSS = `
html.light-theme body, html.light-theme .bg-\\[\\#080C10\\] { background-color: #f8fafc !important; color: #0f172a !important; }
html.light-theme .bg-\\[\\#0F1419\\] { background-color: #ffffff !important; }
html.light-theme .text-white { color: #0f172a !important; }
html.light-theme .text-gray-400 { color: #64748b !important; }
html.light-theme .text-gray-500 { color: #94a3b8 !important; }
html.light-theme .text-gray-300 { color: #475569 !important; }
html.light-theme .text-gray-200 { color: #334155 !important; }
html.light-theme .border-white\\/5 { border-color: #e2e8f0 !important; }
html.light-theme .border-white\\/10 { border-color: #cbd5e1 !important; }
html.light-theme .bg-white\\/5 { background-color: #f1f5f9 !important; }
html.light-theme .bg-white\\/10 { background-color: #e2e8f0 !important; }
html.light-theme .bg-white\\/20 { background-color: #cbd5e1 !important; }
html.light-theme .glass-card {
    background: rgba(255, 255, 255, 0.7) !important;
    border: 1px solid rgba(0, 0, 0, 0.1) !important;
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05) !important;
}
html.light-theme .glass-panel {
    background: rgba(255, 255, 255, 0.8) !important;
    border: 1px solid rgba(0, 0, 0, 0.1) !important;
}
html.light-theme iconify-icon.text-white { color: #0f172a !important; }
html.light-theme iconify-icon.text-gray-400 { color: #64748b !important; }
html.light-theme iconify-icon.text-gray-500 { color: #94a3b8 !important; }
html.light-theme input { color: #0f172a !important; }
html.light-theme input::placeholder { color: #94a3b8 !important; }
html.light-theme .hover\\:text-white:hover { color: #000000 !important; }
html.light-theme .hover\\:bg-white\\/5:hover { background-color: #e2e8f0 !important; }
html.light-theme .bg-black { background-color: #ffffff !important; }
html.light-theme .bg-black\\/40 { background-color: rgba(255, 255, 255, 0.4) !important; }
html.light-theme .sidebar-overlay { background: rgba(255, 255, 255, 0.8) !important; }
html.light-theme .bg-gray-800 { background-color: #cbd5e1 !important; } /* Toggles off state */
`;

function injectThemeStyles() {
    if (document.getElementById('theme-override')) return;
    const styleEl = document.createElement('style');
    styleEl.id = 'theme-override';
    styleEl.innerHTML = lightThemeCSS;
    document.head.appendChild(styleEl);
}

function applyTheme() {
    const isLightMode = localStorage.getItem('theme') === 'light';
    if (isLightMode) {
        document.documentElement.classList.add('light-theme');
    } else {
        document.documentElement.classList.remove('light-theme');
    }
    updateThemeToggles(isLightMode);
}

function toggleTheme() {
    const isLightMode = localStorage.getItem('theme') === 'light';
    if (isLightMode) {
        localStorage.setItem('theme', 'dark');
    } else {
        localStorage.setItem('theme', 'light');
    }
    applyTheme();
}

function updateThemeToggles(isLightMode) {
    const toggles = document.querySelectorAll('.theme-toggle-btn');
    toggles.forEach(toggle => {
        // Since the app defaults to dark mode, a standard toggle is "active" when in Dark Mode
        // We assume active means toggle is 'on' (Dark mode)
        if (!isLightMode) {
            toggle.classList.add('toggle-active', 'bg-teal-500');
            toggle.classList.remove('bg-gray-800');
        } else {
            toggle.classList.remove('toggle-active', 'bg-teal-500');
            toggle.classList.add('bg-gray-800');
        }
    });
}

// Initialize theme on load
injectThemeStyles();
applyTheme();

// Ensure toggles are synced when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    applyTheme();
});
