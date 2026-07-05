import os

files_to_create = [
    "rm-loan-approvals.html",
    "rm-investments.html",
    "rm-meetings.html",
    "rm-notifications.html",
    "rm-profile.html",
    "rm-customer-details.html",
    "rm-search.html",
    "rm-settings.html",
    "rm-priority-queue.html",
    "rm-activity-history.html"
]

def get_template(active_file):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>SBI AI Companion - Placeholder</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script src="https://code.iconify.design/iconify-icon/1.0.7/iconify-icon.min.js"></script>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <script src="navigation.js"></script>
    <style>
        @import url('https://fonts.cdnfonts.com/css/satoshi');
        body {{ font-family: 'Plus Jakarta Sans', 'Satoshi', sans-serif; background-color: #080C10; color: #FFFFFF; }}
        .glass-card {{ background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255, 255, 255, 0.08); backdrop-filter: blur(10px); }}
        .teal-btn {{ background: linear-gradient(135deg, #14B8A6 0%, #0D9488 100%); }}
        .sidebar-overlay {{ background: rgba(8, 12, 16, 0.8); backdrop-filter: blur(8px); }}
        ::-webkit-scrollbar {{ display: none; }}
    </style>
</head>
<body class="w-full h-screen flex flex-col bg-[#080C10] overflow-hidden">
    
    <!-- Header Reusable Component -->
    <header class="shrink-0 pt-14 px-6 pb-4 flex items-center gap-4 bg-[#080C10] z-40">
        <button id="menu-toggle" class="w-10 h-10 flex items-center justify-center rounded-full glass-card active:scale-90 transition-transform">
            <iconify-icon icon="lucide:menu" class="text-xl text-white"></iconify-icon>
        </button>
        <button onclick="safeBack('rm-dashboard.html')" class="w-10 h-10 flex items-center justify-center rounded-full glass-card active:scale-95 transition-all">
            <iconify-icon icon="lucide:arrow-left" class="text-xl text-white"></iconify-icon>
        </button>
        <h1 class="text-xl font-bold text-white tracking-tight capitalize" id="page-title">Page Title</h1>
        <div class="flex-1"></div>
        <button onclick="goTo('rm-ai.html')" class="w-10 h-10 flex items-center justify-center rounded-full glass-card active:scale-95 transition-all">
            <iconify-icon icon="lucide:sparkles" class="text-xl text-teal-400"></iconify-icon>
        </button>
    </header>

    <main class="flex-1 overflow-y-auto px-6 space-y-6 pt-6 pb-12">
        <section class="glass-card rounded-3xl p-8 flex flex-col items-center justify-center text-center min-h-[300px]">
            <div class="w-20 h-20 rounded-full bg-teal-500/10 flex items-center justify-center mb-6">
                <iconify-icon icon="lucide:construction" class="text-4xl text-teal-400"></iconify-icon>
            </div>
            <h2 class="text-2xl font-bold text-white mb-2 capitalize" id="content-title">Coming Soon</h2>
            <p class="text-gray-400 text-sm leading-relaxed max-w-[250px]">
                This module is currently under development. Stay tuned for updates!
            </p>
        </section>
        
        <button onclick="safeBack('rm-dashboard.html')" class="w-full h-14 rounded-2xl border border-white/10 flex items-center justify-center gap-2 text-sm font-bold active:scale-95 transition-all">
            Go Back
        </button>
    </main>

    <!-- Sidebar Navigation Drawer (Hidden by default) -->
    <div id="sidebar" class="fixed inset-0 z-50 pointer-events-none opacity-0 transition-opacity duration-300">
        <div class="sidebar-overlay absolute inset-0 bg-black/40" id="sidebar-overlay"></div>
        <aside class="absolute top-0 left-0 w-72 h-full bg-[#0F1419] shadow-2xl transition-transform duration-300 -translate-x-full" id="sidebar-content">
            <div class="p-6 flex flex-col h-full">
                <div class="flex items-center gap-3 mb-10">
                    <img src="https://api.dicebear.com/7.x/avataaars/svg?seed=RahulMehta&backgroundColor=b6e3f4" class="w-12 h-12 rounded-xl border-2 border-teal-500">
                    <div>
                        <h2 class="text-base font-bold text-white leading-none">Rahul Mehta</h2>
                        <p class="text-[10px] text-teal-400 font-bold mt-1 uppercase tracking-widest">Premium RM</p>
                    </div>
                </div>

                <nav class="flex-1 space-y-1 overflow-y-auto pb-4 no-scrollbar">
                    <a href="rm-dashboard.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:layout-dashboard" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Dashboard</span>
                    </a>
                    <a href="rm-customers.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:users" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Assigned Customers</span>
                    </a>
                    <a href="customer-details.html" class="flex items-center gap-3 p-3 rounded-xl {'bg-teal-500/10 text-teal-400 border border-teal-500/20' if active_file == 'rm-customer-details.html' else 'text-gray-400 hover:text-white hover:bg-white/5'} transition-all">
                        <iconify-icon icon="lucide:contact" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Customer Details</span>
                    </a>
                    <a href="rm-loan-approvals.html" class="flex items-center gap-3 p-3 rounded-xl {'bg-teal-500/10 text-teal-400 border border-teal-500/20' if active_file == 'rm-loan-approvals.html' else 'text-gray-400 hover:text-white hover:bg-white/5'} transition-all">
                        <iconify-icon icon="lucide:file-check" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Loan Approvals</span>
                    </a>
                    <a href="rm-investments.html" class="flex items-center gap-3 p-3 rounded-xl {'bg-teal-500/10 text-teal-400 border border-teal-500/20' if active_file == 'rm-investments.html' else 'text-gray-400 hover:text-white hover:bg-white/5'} transition-all">
                        <iconify-icon icon="lucide:line-chart" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Investment Suggestions</span>
                    </a>
                    <a href="rm-meetings.html" class="flex items-center gap-3 p-3 rounded-xl {'bg-teal-500/10 text-teal-400 border border-teal-500/20' if active_file == 'rm-meetings.html' else 'text-gray-400 hover:text-white hover:bg-white/5'} transition-all">
                        <iconify-icon icon="lucide:calendar" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Meeting Schedule</span>
                    </a>
                    <a href="rm-ai.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:sparkles" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">AI Insights</span>
                    </a>
                    <a href="rm-chat.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:message-square" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">RM AI Chat</span>
                    </a>
                    <a href="rm-notifications.html" class="flex items-center gap-3 p-3 rounded-xl {'bg-teal-500/10 text-teal-400 border border-teal-500/20' if active_file == 'rm-notifications.html' else 'text-gray-400 hover:text-white hover:bg-white/5'} transition-all">
                        <iconify-icon icon="lucide:bell" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Notifications</span>
                    </a>
                    <a href="rm-profile.html" class="flex items-center gap-3 p-3 rounded-xl {'bg-teal-500/10 text-teal-400 border border-teal-500/20' if active_file == 'rm-profile.html' else 'text-gray-400 hover:text-white hover:bg-white/5'} transition-all">
                        <iconify-icon icon="lucide:user" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Profile</span>
                    </a>
                </nav>

                <div class="pt-6 border-t border-white/5 mt-auto">
                    <button onclick="goTo('login.html')" class="w-full h-12 flex items-center justify-center gap-3 rounded-xl bg-red-500/10 border border-red-500/20 text-red-500 text-xs font-black uppercase tracking-widest active:scale-95 transition-all">
                        <iconify-icon icon="lucide:log-out" class="text-lg"></iconify-icon>
                        Logout
                    </button>
                </div>
            </div>
        </aside>
    </div>

    <script>
        // Set dynamic title using navigation.js utility
        const filename = window.location.pathname.split('/').pop().replace('.html', '');
        const formattedTitle = formatPageTitle(filename);
        
        document.getElementById('page-title').innerText = formattedTitle;
        document.getElementById('content-title').innerText = formattedTitle;
        
        // RM specific formatting for document title
        if (filename.startsWith('rm-') && filename !== 'rm-ai' && filename !== 'rm-chat') {{
            document.title = `SBI AI Companion - RM ${{formattedTitle}}`;
        }} else {{
            document.title = `SBI AI Companion - ${{formattedTitle}}`;
        }}

        // Sidebar interactions
        const menuBtn = document.getElementById('menu-toggle');
        const sidebar = document.getElementById('sidebar');
        const sidebarOverlay = document.getElementById('sidebar-overlay');
        const sidebarContent = document.getElementById('sidebar-content');

        const openSidebar = () => {{
            if(!sidebar) return;
            sidebar.classList.remove('pointer-events-none', 'opacity-0');
            sidebar.classList.add('opacity-100');
            sidebarContent.classList.remove('-translate-x-full');
            sidebarContent.classList.add('translate-x-0');
        }};

        const closeSidebar = () => {{
            if(!sidebar) return;
            sidebar.classList.add('opacity-0');
            sidebarContent.classList.remove('translate-x-0');
            sidebarContent.classList.add('-translate-x-full');
            setTimeout(() => {{
                sidebar.classList.add('pointer-events-none');
            }}, 300);
        }};

        if(menuBtn) menuBtn.addEventListener('click', openSidebar);
        if(sidebarOverlay) sidebarOverlay.addEventListener('click', closeSidebar);
    </script>
</body>
</html>
"""

for f in files_to_create:
    with open(f, 'w', encoding='utf-8') as fh:
        fh.write(get_template(f))

print("Created all placeholder files successfully.")
