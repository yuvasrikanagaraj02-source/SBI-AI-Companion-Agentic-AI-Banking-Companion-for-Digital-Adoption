# SBI AI Companion Hackathon UI Consistency Rules

When editing or generating UI code for this project, you MUST strictly adhere to the following UI design system.

====================================================
GLOBAL RULES
====================================================

Every screen must look like it belongs to the exact same app.
Never invent a new design language, spacing scale, typography, colors, border radius, shadows, navigation, header layout, card styling, button styles, or icon style.

====================================================
DESIGN SYSTEM
====================================================

Background: #080C10
Primary Color: #14B8A6
Secondary: #0D9488
Accent: #2DD4BF

Glass Card:
background: rgba(255,255,255,0.03)
border: rgba(255,255,255,0.08)
backdrop blur: 10px-12px

Rounded Corners:
Cards: rounded-3xl
Buttons: rounded-2xl
Inputs: rounded-2xl
Small pills: rounded-xl

Typography:
Font: Plus Jakarta Sans
Fallback: Satoshi
Page Title: text-xl font-extrabold
Section Titles: uppercase tracking-widest text-xs font-bold
Body: text-xs text-gray-400

====================================================
COMPONENTS
====================================================

HEADER:
Reuse the existing DashboardHeader component. Contains Profile image, Hello User, Digital Success Score, Search button, Notification button.

BOTTOM NAVIGATION:
Reuse the existing Bottom Navigation component. Links: Home, Invest, AI Floating Button, Pay, Menu.

CARDS:
Use `glass-card rounded-3xl p-6` (padding 24px) for all information blocks.

BUTTONS:
Primary: gradient #14B8A6 to #0D9488, rounded-2xl, h-14 (56px), uppercase, font-black, tracking-widest.
Secondary: glass, border white/10, rounded-2xl.

ICONS:
Only use Lucide Icons via Iconify.

SPACING:
Page padding: px-6
Vertical spacing: space-y-6
Cards: space-y-4

ANIMATIONS:
Very subtle (scale, opacity, loading spinner).

AI COMPONENTS:
Every page should contain at least one AI Insight Card (Glass Card, Sparkles icon, Teal accent, Recommendation text).

FORMS:
Inputs: dark, glass, rounded-2xl, white text, teal focus.
