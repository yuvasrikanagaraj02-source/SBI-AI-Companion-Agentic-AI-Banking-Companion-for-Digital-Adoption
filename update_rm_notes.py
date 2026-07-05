import re

with open('rm-notes.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add navigation.js
if '<script src="navigation.js"></script>' not in content:
    content = content.replace('</head>', '    <script src="navigation.js"></script>\n</head>')

# 2. Fix RM Header & Remove Vue v-scope
content = re.sub(r'<div v-scope="\{ \.\.\.\{&quot;notifications&quot;:3\}, \$emit\(\) \{\} \}">\s*(<header.*?>)', r'\1', content, flags=re.DOTALL)
content = re.sub(r'</header>\s*</div>\s*<!-- /component: RMHeader', r'</header>\n<!-- /component: RMHeader', content)

# Header Buttons
content = content.replace('@click="$emit(\'toggleMenu\')"', 'onclick="openSidebar()"')
content = content.replace('@click="$emit(\'search\')"', 'onclick="goTo(\'search.html\')"')
content = content.replace('@click="$emit(\'notifications\')"', 'onclick="goTo(\'rm-notifications.html\')"')
content = content.replace('@click="$emit(\'settings\')"', 'onclick="goTo(\'settings.html\')"')
content = content.replace('@click="$emit(\'profileClick\')"', 'onclick="goTo(\'rm-profile.html\')"')

# 3. Add RM Sidebar (Just before <script> tags at the end)
sidebar_html = """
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
                    <a href="customer-details.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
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
                    <a href="rm-notes.html" class="flex items-center gap-3 p-3 rounded-xl bg-teal-500/10 text-teal-400 border border-teal-500/20 transition-all">
                        <iconify-icon icon="lucide:file-text" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">Notes</span>
                    </a>
                    <a href="rm-ai.html" class="flex items-center gap-3 p-3 rounded-xl text-gray-400 hover:text-white hover:bg-white/5 transition-all">
                        <iconify-icon icon="lucide:sparkles" class="text-xl"></iconify-icon>
                        <span class="text-sm font-bold">AI Insights</span>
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
"""

# Only add sidebar if it doesn't already exist
if 'id="sidebar"' not in content:
    content = content.replace('<script>', sidebar_html + '\n    <script>')

# 5. Create Note Button
content = content.replace(
    '<button class="w-full h-14 rounded-2xl border-2 border-dashed border-teal-500/30 flex items-center justify-center gap-2 text-teal-400 font-bold active:scale-95 transition-all hover:bg-teal-500/5">',
    '<button onclick="openModal()" class="w-full h-14 rounded-2xl border-2 border-dashed border-teal-500/30 flex items-center justify-center gap-2 text-teal-400 font-bold active:scale-95 transition-all hover:bg-teal-500/5">'
)

# 7. Bottom Navigation & Remove Vue v-scope
content = re.sub(r'<div v-scope="\{ \.\.\.\{.*?\}.*?\}">.*?<nav', r'<nav', content, flags=re.DOTALL)
content = re.sub(r'</nav>\s*</div>\s*<!-- /component: BottomNavigation', r'</nav>\n<!-- /component: BottomNavigation', content)

content = content.replace(':href="homeHref"', 'onclick="goTo(\'rm-dashboard.html\')"')
content = content.replace(':href="investHref"', 'onclick="goTo(\'rm-investments.html\')"')
content = content.replace(':href="payHref"', 'onclick="goTo(\'payments.html\')"')
content = content.replace(':href="menuHref"', 'onclick="openSidebar()"')
content = content.replace('@click="$emit(\'aiClick\')"', 'onclick="goTo(\'rm-ai.html\')"')
content = content.replace(':class="{ \'text-teal-400\': activeItem === \'home\', \'text-gray-500 hover:text-white\': activeItem !== \'home\' }"', 'class="text-gray-500 hover:text-white"')
content = content.replace(':class="{ \'text-teal-400\': activeItem === \'invest\', \'text-gray-500 hover:text-white\': activeItem !== \'invest\' }"', 'class="text-gray-500 hover:text-white"')
content = content.replace(':class="{ \'text-teal-400\': activeItem === \'pay\', \'text-gray-500 hover:text-white\': activeItem !== \'pay\' }"', 'class="text-gray-500 hover:text-white"')
content = content.replace(':class="{ \'text-teal-400\': activeItem === \'menu\', \'text-gray-500 hover:text-white\': activeItem !== \'menu\' }"', 'class="text-gray-500 hover:text-white"')
# Ensure they look like links still
content = content.replace('onclick="goTo(\'rm-dashboard.html\')"', 'href="javascript:void(0)" onclick="goTo(\'rm-dashboard.html\')"')
content = content.replace('onclick="goTo(\'rm-investments.html\')"', 'href="javascript:void(0)" onclick="goTo(\'rm-investments.html\')"')
content = content.replace('onclick="goTo(\'payments.html\')"', 'href="javascript:void(0)" onclick="goTo(\'payments.html\')"')
content = content.replace('onclick="openSidebar()"', 'href="javascript:void(0)" onclick="openSidebar()"')

# 9. Modal Buttons
content = content.replace('<button class="flex-1 h-12 rounded-2xl teal-gradient text-sm font-bold text-white active:scale-95 transition-all">Save Note</button>', 
                          '<button class="flex-1 h-12 rounded-2xl teal-gradient text-sm font-bold text-white active:scale-95 transition-all" onclick="saveNote()">Save Note</button>')

# 10. Search Box
content = content.replace('id="search-notes"', 'id="search-notes" onkeyup="filterNotes()"')

# 11. Filter Chips
chips_html = """
<div class="flex gap-2 overflow-x-auto no-scrollbar pb-1 px-6 -mx-6" id="filter-chips">
    <button class="filter-chip px-4 py-2 rounded-xl text-xs font-bold whitespace-nowrap teal-gradient text-white" data-filter="all">All Notes</button>
    <button class="filter-chip px-4 py-2 rounded-xl text-xs font-bold whitespace-nowrap glass-card text-gray-400" data-filter="Follow-up">Follow-up</button>
    <button class="filter-chip px-4 py-2 rounded-xl text-xs font-bold whitespace-nowrap glass-card text-gray-400" data-filter="Important">Important</button>
    <button class="filter-chip px-4 py-2 rounded-xl text-xs font-bold whitespace-nowrap glass-card text-gray-400" data-filter="Action">Action</button>
    <button class="filter-chip px-4 py-2 rounded-xl text-xs font-bold whitespace-nowrap glass-card text-gray-400" data-filter="Completed">Completed</button>
</div>
"""
content = re.sub(r'<div class="flex gap-2 overflow-x-auto no-scrollbar pb-1 px-6 -mx-6">.*?</div>', chips_html, content, flags=re.DOTALL)

# 12. Expand/Collapse
content = content.replace('onclick="this.parentElement.classList.toggle(\'expanded\')"', 'onclick="toggleNote(this.parentElement)"')

# Inject JavaScript logic
js_logic = """
        // Navigation Utilities & Dynamic Title setup
        const filename = window.location.pathname.split('/').pop().replace('.html', '');
        const formattedTitle = formatPageTitle(filename);
        if (filename.startsWith('rm-') && filename !== 'rm-ai' && filename !== 'rm-chat') {
            document.title = `SBI AI Companion - RM ${formattedTitle}`;
        } else {
            document.title = `SBI AI Companion - ${formattedTitle}`;
        }
        
        // Sidebar interactions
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

        if(sidebarOverlay) sidebarOverlay.addEventListener('click', closeSidebar);

        // Notes Logic
        const toggleNote = (element) => {
            const isExpanded = element.classList.contains('expanded');
            // Collapse all
            document.querySelectorAll('.note-item').forEach(el => el.classList.remove('expanded'));
            // Expand clicked if it wasn't already
            if (!isExpanded) {
                element.classList.add('expanded');
            }
        };

        const saveNote = () => {
            hideModal();
            // Show toast (create temporary element)
            const toast = document.createElement('div');
            toast.className = 'fixed top-10 left-1/2 transform -translate-x-1/2 bg-[#14B8A6] text-white px-6 py-3 rounded-full shadow-2xl z-50 font-bold text-sm transition-all duration-300 translate-y-0 opacity-100';
            toast.innerText = 'Note saved successfully!';
            document.body.appendChild(toast);
            setTimeout(() => {
                toast.classList.add('-translate-y-10', 'opacity-0');
                setTimeout(() => toast.remove(), 300);
            }, 3000);
        };

        const filterNotes = () => {
            const query = document.getElementById('search-notes').value.toLowerCase();
            const activeFilter = document.querySelector('.filter-chip.teal-gradient')?.getAttribute('data-filter') || 'all';
            
            document.querySelectorAll('.note-item').forEach(note => {
                const text = note.innerText.toLowerCase();
                
                let matchesSearch = text.includes(query);
                let matchesTag = activeFilter === 'all';
                
                if (!matchesTag) {
                    // Check if note has a tag matching activeFilter
                    // We assume tags are rendered inside the note text or we can just do a basic text check
                    matchesTag = text.includes(activeFilter.toLowerCase());
                }

                if (matchesSearch && matchesTag) {
                    note.style.display = 'block';
                } else {
                    note.style.display = 'none';
                }
            });
        };

        // Chip selection logic
        document.querySelectorAll('.filter-chip').forEach(chip => {
            chip.addEventListener('click', () => {
                const wasActive = chip.classList.contains('teal-gradient');
                
                // Reset all
                document.querySelectorAll('.filter-chip').forEach(c => {
                    c.classList.remove('teal-gradient', 'text-white');
                    c.classList.add('glass-card', 'text-gray-400');
                });

                if (!wasActive || chip.getAttribute('data-filter') === 'all') {
                    // Activate this one
                    chip.classList.remove('glass-card', 'text-gray-400');
                    chip.classList.add('teal-gradient', 'text-white');
                } else {
                    // Fallback to all if deselecting
                    const allChip = document.querySelector('.filter-chip[data-filter="all"]');
                    allChip.classList.remove('glass-card', 'text-gray-400');
                    allChip.classList.add('teal-gradient', 'text-white');
                }
                
                filterNotes();
            });
        });
"""

content = content.replace("document.querySelectorAll('a').forEach(link => {", js_logic + "\n        // document.querySelectorAll('a').forEach")

with open('rm-notes.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Successfully updated rm-notes.html")
