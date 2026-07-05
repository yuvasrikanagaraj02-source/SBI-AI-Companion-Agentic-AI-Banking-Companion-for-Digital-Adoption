const fs = require('fs');
const path = require('path');

const PLACEHOLDERS = [
  'accounts.html', 'locker.html', 'ai-companion.html', 'notifications.html', 
  'profile.html', 'settings.html', 'search.html', 'menu.html', 
  'loan-application.html', 'loan-details.html', 'loan-comparison.html', 
  'emi-calculator.html', 'gold-loan.html', 'rm-chat.html', 
  'payment-history.html', 'new-payment.html', 'send-money.html', 
  'upi-settings.html', 'ai-upi-guide.html', 'bank-transfer.html', 'bill-payments.html',
  'dashboard.html',
  'rm-customers.html', 'customer-details.html', 'rm-loan-approvals.html', 
  'rm-investments.html', 'rm-ai.html', 'rm-notifications.html', 'rm-profile.html',
  'admin-users.html', 'admin-employees.html', 'admin-branches.html', 
  'admin-fraud.html', 'admin-ai.html', 'admin-audit.html', 
  'admin-reports.html', 'admin-settings.html', 'admin-profile.html',
  'document-upload.html', 'verification.html', 'kyc-completed.html', 'kyc-history.html'
];

const TEMPLATE = `<!DOCTYPE html>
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
        body { font-family: 'Plus Jakarta Sans', 'Satoshi', sans-serif; background-color: #080C10; color: #FFFFFF; }
        .glass-card { background: rgba(255, 255, 255, 0.03); border: 1px solid rgba(255, 255, 255, 0.08); backdrop-filter: blur(10px); }
        .teal-btn { background: linear-gradient(135deg, #14B8A6 0%, #0D9488 100%); }
    </style>
</head>
<body class="w-full h-screen flex flex-col bg-[#080C10]">
    
    <!-- Header Reusable Component -->
    <header class="shrink-0 pt-14 px-6 pb-4 flex items-center gap-4 bg-[#080C10]">
        <button onclick="window.history.back()" class="w-10 h-10 flex items-center justify-center rounded-full glass-card active:scale-95 transition-all">
            <iconify-icon icon="lucide:arrow-left" class="text-xl text-white"></iconify-icon>
        </button>
        <h1 class="text-xl font-bold text-white tracking-tight capitalize" id="page-title">Page Title</h1>
        <div class="flex-1"></div>
        <button onclick="goTo('ai-companion.html')" class="w-10 h-10 flex items-center justify-center rounded-full glass-card active:scale-95 transition-all">
            <iconify-icon icon="lucide:sparkles" class="text-xl text-teal-400"></iconify-icon>
        </button>
    </header>

    <main class="flex-1 overflow-y-auto px-6 space-y-6 pt-6 pb-32">
        <section class="glass-card rounded-3xl p-8 flex flex-col items-center justify-center text-center min-h-[300px]">
            <div class="w-20 h-20 rounded-full bg-teal-500/10 flex items-center justify-center mb-6">
                <iconify-icon icon="lucide:construction" class="text-4xl text-teal-400"></iconify-icon>
            </div>
            <h2 class="text-2xl font-bold text-white mb-2 capitalize" id="content-title">Coming Soon</h2>
            <p class="text-gray-400 text-sm leading-relaxed max-w-[250px]">
                This module is currently under development. Stay tuned for updates!
            </p>
        </section>
        
        <button onclick="window.history.back()" class="w-full h-14 rounded-2xl border border-white/10 flex items-center justify-center gap-2 text-sm font-bold active:scale-95 transition-all">
            Go Back
        </button>
    </main>

    <!-- Bottom Navigation Reusable Component -->
    <nav class="fixed bottom-0 left-0 right-0 h-[84px] bg-[#080C10]/95 backdrop-blur-[24px] border-t border-white/5 px-6 flex items-center justify-between pb-[24px] z-50">
        <a href="dashboard.html" class="flex flex-col items-center gap-1 transition-colors duration-[250ms] text-gray-500 hover:text-white" data-nav="home">
            <iconify-icon icon="lucide:layout-dashboard" class="text-xl"></iconify-icon>
            <span class="text-[10px] font-bold">Home</span>
        </a>
        <a href="investments.html" class="flex flex-col items-center gap-1 transition-colors duration-[250ms] text-gray-500 hover:text-white" data-nav="invest">
            <iconify-icon icon="lucide:line-chart" class="text-xl"></iconify-icon>
            <span class="text-[10px] font-bold">Invest</span>
        </a>
        <div class="relative -top-6">
            <button onclick="goTo('ai-companion.html')" class="w-[68px] h-[68px] rounded-full bg-gradient-to-br from-[#14B8A6] to-[#0D9488] shadow-[0_0_40px_rgba(20,184,166,0.45)] flex items-center justify-center border-[6px] border-[#080C10] transition-transform active:scale-95">
                <iconify-icon icon="lucide:sparkles" class="text-2xl text-white"></iconify-icon>
            </button>
        </div>
        <a href="payments.html" class="flex flex-col items-center gap-1 transition-colors duration-[250ms] text-gray-500 hover:text-white" data-nav="pay">
            <iconify-icon icon="lucide:send" class="text-xl"></iconify-icon>
            <span class="text-[10px] font-bold">Pay</span>
        </a>
        <a href="menu.html" class="flex flex-col items-center gap-1 transition-colors duration-[250ms] text-gray-500 hover:text-white" data-nav="menu">
            <iconify-icon icon="lucide:settings-2" class="text-xl"></iconify-icon>
            <span class="text-[10px] font-bold">Menu</span>
        </a>
    </nav>
    <script>
        // Set dynamic title
        const filename = window.location.pathname.split('/').pop().replace('.html', '').replace(/-/g, ' ');
        document.getElementById('page-title').innerText = filename || 'Module';
        document.getElementById('content-title').innerText = filename || 'Module';
    </script>
</body>
</html>`;

PLACEHOLDERS.forEach(file => {
    const fullPath = path.join(__dirname, file);
    if (!fs.existsSync(fullPath)) {
        fs.writeFileSync(fullPath, TEMPLATE);
        console.log('Generated:', file);
    } else {
        console.log('Exists, skipping:', file);
    }
});
