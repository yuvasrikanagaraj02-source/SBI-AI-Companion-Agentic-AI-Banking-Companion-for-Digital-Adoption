import re

with open('rm-scheduler.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add navigation.js to head
if 'navigation.js' not in content:
    content = content.replace('</head>', '    <script src="navigation.js"></script>\n</head>')

# 2. Replace current header with RM header
header_pattern = re.compile(r'<!-- component: RMHeader.*?<!-- /component: RMHeader [^\n]*\n', re.DOTALL)
rm_header = '''    <header class="shrink-0 pt-14 px-6 pb-4 flex items-center gap-4 bg-[#080C10] z-40">
        <button id="menu-toggle" class="w-10 h-10 flex items-center justify-center rounded-full glass-card active:scale-90 transition-transform">
            <iconify-icon icon="lucide:menu" class="text-xl text-white"></iconify-icon>
        </button>
        <button onclick="safeBack('rm-dashboard.html')" class="w-10 h-10 flex items-center justify-center rounded-full glass-card active:scale-95 transition-all">
            <iconify-icon icon="lucide:arrow-left" class="text-xl text-white"></iconify-icon>
        </button>
        <h1 class="text-xl font-bold text-white tracking-tight capitalize" id="page-title">Scheduler</h1>
        <div class="flex-1"></div>
        <button onclick="goTo('rm-ai.html')" class="w-10 h-10 flex items-center justify-center rounded-full glass-card active:scale-95 transition-all">
            <iconify-icon icon="lucide:sparkles" class="text-xl text-teal-400"></iconify-icon>
        </button>
    </header>
'''
content = header_pattern.sub(rm_header, content)

# Remove Petite Vue component scope on <body> if any, wait, it was in <div v-scope="..."> around the header.
# Actually, let's fix the v-scope wrapping the header.
vscope_pattern = re.compile(r'<div v-scope="\{ \.\.\.\{&quot;showNotification&quot;:true\}, \\(\) \{\} \}">\s*(<header.*?</header>)\s*</div>', re.DOTALL)
content = vscope_pattern.sub(rm_header, content)

# 3. Replace superdesign link for back button in the content section
content = re.sub(
    r'<a href="https://draft-.*?.preview.superdesign.dev"[^>]*id="back-to-dashboard"[^>]*>',
    r'<button onclick="safeBack(\'rm-dashboard.html\')" id="back-to-dashboard" class="text-gray-400 hover:text-white transition-colors">',
    content
)
content = content.replace('</iconify-icon>\n                        </a>', '</iconify-icon>\n                        </button>')

# 4. Remove all petite vue
content = re.sub(r'<script src="https://cdn.jsdelivr.net/npm/petite-vue.*?></script>\n?', '', content)

# 5. Add Sidebar and dynamic title script
sidebar_and_script = '''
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
                    <a href="rm-customer-details.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:contact" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Customer Details</span>
                    </a>
                    <a href="rm-loan-approvals.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:file-check" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Loan Approvals</span>
                    </a>
                    <a href="rm-investments.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:line-chart" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Investment Suggestions</span>
                    </a>
                    <a href="rm-meetings.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:calendar" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Meeting Schedule</span>
                    </a>
                    <a href="rm-priority-queue.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:list-ordered" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Priority Queue</span>
                    </a>
                    <a href="rm-scheduler.html" class="flex items-center gap-3 p-3 rounded-xl bg-teal-500/10 text-teal-400 border border-teal-500/20 transition-all">
                        <iconify-icon icon="lucide:calendar-clock" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Scheduler</span>
                    </a>
                    <a href="rm-ai.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:sparkles" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">AI Insights</span>
                    </a>
                    <a href="rm-chat.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:message-square" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">RM AI Chat</span>
                    </a>
                    <a href="rm-notifications.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:bell" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Notifications</span>
                    </a>
                    <a href="rm-profile.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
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
        
        document.querySelectorAll('#page-title').forEach(el => {
            el.innerText = formattedTitle;
        });
        
        document.title = SBI AI Companion - RM ;

        // Sidebar interactions
        const menuBtn = document.getElementById('menu-toggle');
        const sidebar = document.getElementById('sidebar');
        const sidebarOverlay = document.getElementById('sidebar-overlay');
        const sidebarContent = document.getElementById('sidebar-content');

        const openSidebar = () => {
            if(!sidebar) return;
            sidebar.classList.remove('pointer-events-none', 'opacity-0');
            sidebar.classList.add('opacity-100');
            sidebarContent.classList.remove('-translate-x-full');
            sidebarContent.classList.add('translate-x-0');
        };

        const closeSidebar = () => {
            if(!sidebar) return;
            sidebar.classList.add('opacity-0');
            sidebarContent.classList.remove('translate-x-0');
            sidebarContent.classList.add('-translate-x-full');
            setTimeout(() => {
                sidebar.classList.add('pointer-events-none');
            }, 300);
        };

        if(menuBtn) menuBtn.addEventListener('click', openSidebar);
        if(sidebarOverlay) sidebarOverlay.addEventListener('click', closeSidebar);
    </script>
'''

# Replace old mock sidebar and script
old_sidebar_script = re.compile(r'<!-- Hidden Sidebar.*?</html>', re.DOTALL)
content = old_sidebar_script.sub(sidebar_and_script + '\n</body>\n</html>', content)

# Make sure ID on internal scheduler h2 is also page-title if it's not already
content = content.replace('<h2 class="text-xl font-extrabold tracking-tight">Scheduler</h2>', '<h2 class="text-xl font-extrabold tracking-tight" id="page-title">Scheduler</h2>')

with open('rm-scheduler.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Done")
