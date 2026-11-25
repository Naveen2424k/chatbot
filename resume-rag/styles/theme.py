"""
Centralized Enterprise SaaS Design System for TalentSync AI.
Implements the #6C4BF4 / #1C1B3B / #F7F8FC design tokens, Lucide-style SVG sidebar icons,
responsive cards, compact top bar, hero banner, and clean Streamlit widget overrides.
"""

_LUCIDE_ICONS = {
    "Dashboard": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/><polyline points="9 22 9 12 15 12 15 22"/></svg>',
    "Upload Resumes": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14.899A7 7 0 1 1 15.71 8h1.79a4.5 4.5 0 0 1 2.5 8.242"/><path d="M12 12v9"/><path d="m16 16-4-4-4 4"/></svg>',
    "Resume Library": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 17 12 22 22 17"/><polyline points="2 12 12 17 22 12"/></svg>',
    "AI Resume Chatbot": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
    "Candidate Search": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>',
    "ATS Resume Ranking": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="M18 17V9"/><path d="M13 17V5"/><path d="M8 17v-3"/></svg>',
    "Job Description Matching": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>',
    "Candidate Comparison": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="m2 16 3-8 3 8c-.87.65-1.92 1-3 1s-2.13-.35-3-1Z"/><path d="M7 21h10"/><path d="M12 3v18"/><path d="M3 7h2c2 0 5-1 7-2 2 1 5 2 7 2h2"/></svg>',
    "Analytics": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 3v18h18"/><path d="m19 9-5 5-4-4-3 3"/></svg>',
    "Settings": '<svg xmlns="http://www.w3.org/2000/svg" width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="CURRENT" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12.22 2h-.44a2 2 0 0 0-2 2v.18a2 2 0 0 1-1 1.73l-.43.25a2 2 0 0 1-2 0l-.15-.08a2 2 0 0 0-2.73.73l-.22.38a2 2 0 0 0 .73 2.73l.15.1a2 2 0 0 1 1 1.72v.51a2 2 0 0 1-1 1.74l-.15.09a2 2 0 0 0-.73 2.73l.22.38a2 2 0 0 0 2.73.73l.15-.08a2 2 0 0 1 2 0l.43.25a2 2 0 0 1 1 1.73V20a2 2 0 0 0 2 2h.44a2 2 0 0 0 2-2v-.18a2 2 0 0 1 1-1.73l.43-.25a2 2 0 0 1 2 0l.15.08a2 2 0 0 0 2.73-.73l.22-.39a2 2 0 0 0-.73-2.73l-.15-.08a2 2 0 0 1-1-1.74v-.5a2 2 0 0 1 1-1.74l.15-.09a2 2 0 0 0 .73-2.73l-.22-.38a2 2 0 0 0-2.73-.73l-.15.08a2 2 0 0 1-2 0l-.43-.25a2 2 0 0 1-1-1.73V4a2 2 0 0 0-2-2z"/><circle cx="12" cy="12" r="3"/></svg>',
}


def _svg_data_uri(svg: str, color: str) -> str:
    import urllib.parse
    encoded = urllib.parse.quote(svg.replace("CURRENT", color))
    return f"data:image/svg+xml,{encoded}"


def _build_sidebar_icon_css() -> str:
    rules = []
    for label, svg in _LUCIDE_ICONS.items():
        muted_uri = _svg_data_uri(svg, "#A5B4FC")
        active_uri = _svg_data_uri(svg, "#FFFFFF")
        rules.append(f"""
        [data-testid="stSidebar"] .st-key-nav_btn_{label.replace(' ', '_')} button::before {{
            content: "";
            display: inline-block;
            width: 17px;
            height: 17px;
            margin-right: 10px;
            flex-shrink: 0;
            background-image: url("{muted_uri}");
            background-size: contain;
            background-repeat: no-repeat;
            background-position: center;
        }}
        [data-testid="stSidebar"] .st-key-nav_btn_{label.replace(' ', '_')} button[kind="primary"]::before,
        [data-testid="stSidebar"] .st-key-nav_btn_{label.replace(' ', '_')} button:hover::before {{
            background-image: url("{active_uri}");
        }}
        """)
    return "\n".join(rules)


def get_custom_css(theme_mode: str = "light") -> str:
    sidebar_icon_css = _build_sidebar_icon_css()

    css = """<style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

        :root {
            --ts-primary: #6C4BF4;
            --ts-secondary: #4F46E5;
            --ts-sidebar-bg: #1C1B3B;
            --ts-bg-app: #F7F8FC;
            --ts-bg-card: #FFFFFF;
            --ts-bg-card-alt: #F1F5F9;
            --ts-text-main: #111827;
            --ts-text-sub: #334155;
            --ts-text-muted: #64748B;
            --ts-border: #E2E8F0;
            --ts-border-hover: #6C4BF4;
            --ts-success: #16A34A;
            --ts-warning: #F59E0B;
            --ts-error: #EF4444;
            --ts-pill-bg: #EEF2FF;
            --ts-pill-text: #4338CA;
            --ts-pill-border: #C7D2FE;
            --ts-shadow-sm: 0 1px 3px rgba(15, 23, 42, 0.05), 0 1px 2px rgba(15, 23, 42, 0.03);
            --ts-shadow-md: 0 4px 16px -2px rgba(15, 23, 42, 0.06), 0 2px 6px -1px rgba(15, 23, 42, 0.04);
            --ts-shadow-hover: 0 10px 24px -4px rgba(108, 75, 244, 0.14);
        }

        html, body, [class*="css"], .stApp {
            font-family: 'Inter', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
            background-color: var(--ts-bg-app) !important;
            color: var(--ts-text-main) !important;
        }

        code, pre {
            font-family: 'JetBrains Mono', monospace !important;
        }

        /* Clean up Streamlit Top Chrome */
        [data-testid="stHeader"] {
            background: transparent !important;
            height: 2.2rem !important;
        }
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        [data-testid="stAppDeployButton"] { display: none; }

        /* Main Container */
        .main .block-container {
            padding-top: 0.75rem !important;
            padding-bottom: 2.5rem !important;
            padding-left: 2rem !important;
            padding-right: 2rem !important;
            max-width: 1440px !important;
        }

        /* Custom Thin Scrollbars */
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: transparent; }
        ::-webkit-scrollbar-thumb { background: rgba(100, 116, 139, 0.25); border-radius: 9999px; }
        ::-webkit-scrollbar-thumb:hover { background: rgba(108, 75, 244, 0.55); }

        /* ==================== DARK NAVY-PURPLE SIDEBAR (#1C1B3B) ==================== */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #1C1B3B 0%, #161532 100%) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.08) !important;
            min-width: 260px !important;
            max-width: 270px !important;
        }
        [data-testid="stSidebar"] [data-testid="stSidebarContent"] {
            padding-top: 1.15rem !important;
            padding-left: 0.9rem !important;
            padding-right: 0.9rem !important;
        }
        [data-testid="stSidebar"] hr {
            border-color: rgba(255, 255, 255, 0.1) !important;
            margin: 0.85rem 0 !important;
        }

        /* Sidebar Navigation Buttons */
        [data-testid="stSidebar"] .stButton {
            margin-bottom: 0.15rem !important;
        }
        [data-testid="stSidebar"] .stButton > button {
            width: 100% !important;
            justify-content: flex-start !important;
            text-align: left !important;
            padding: 0.55rem 0.85rem !important;
            border-radius: 10px !important;
            font-size: 0.875rem !important;
            font-weight: 500 !important;
            min-height: 38px !important;
            transition: all 0.16s ease !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="secondary"] {
            background: transparent !important;
            color: #CBD5E1 !important;
            border: 1px solid transparent !important;
            box-shadow: none !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="secondary"] * {
            color: #CBD5E1 !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
            background: rgba(108, 75, 244, 0.18) !important;
            color: #FFFFFF !important;
            border-color: rgba(108, 75, 244, 0.35) !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover * {
            color: #FFFFFF !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background: linear-gradient(90deg, #6C4BF4 0%, #5B3DF0 100%) !important;
            color: #FFFFFF !important;
            border: 1px solid rgba(255, 255, 255, 0.15) !important;
            font-weight: 600 !important;
            box-shadow: 0 4px 14px rgba(108, 75, 244, 0.4) !important;
        }
        [data-testid="stSidebar"] .stButton > button[kind="primary"] * {
            color: #FFFFFF !important;
        }

        /* ==================== TOP NAVIGATION BAR ==================== */
        .ts-topbar {
            background: #FFFFFF;
            border: 1px solid var(--ts-border);
            border-radius: 12px;
            padding: 0.7rem 1.25rem;
            margin-bottom: 1.1rem;
            box-shadow: var(--ts-shadow-sm);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1rem;
            flex-wrap: wrap;
        }
        .ts-topbar-left {
            display: flex;
            align-items: center;
            gap: 0.75rem;
        }
        .ts-topbar-icon {
            width: 34px;
            height: 34px;
            border-radius: 9px;
            background: #EEF2FF;
            color: #6C4BF4;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }
        .ts-topbar-title {
            font-size: 1rem;
            font-weight: 700;
            color: #111827;
            line-height: 1.2;
        }
        .ts-topbar-breadcrumb {
            font-size: 0.76rem;
            color: #64748B;
            margin-top: 0.1rem;
            display: flex;
            align-items: center;
            gap: 0.35rem;
        }
        .ts-topbar-right {
            display: flex;
            align-items: center;
            gap: 0.85rem;
        }
        .ts-notif-btn {
            position: relative;
            width: 34px;
            height: 34px;
            border-radius: 9px;
            background: #F8FAFC;
            border: 1px solid #E2E8F0;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #475569;
        }
        .ts-notif-dot {
            position: absolute;
            top: 6px;
            right: 7px;
            width: 7px;
            height: 7px;
            background: #EF4444;
            border-radius: 50%;
            border: 1.5px solid #FFFFFF;
        }
        .ts-user-chip {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.25rem 0.65rem 0.25rem 0.3rem;
            border-radius: 9999px;
            background: #F8FAFC;
            border: 1px solid #E2E8F0;
        }
        .ts-user-avatar {
            width: 28px;
            height: 28px;
            border-radius: 50%;
            background: linear-gradient(135deg, #6C4BF4 0%, #4F46E5 100%);
            color: #FFFFFF;
            font-size: 0.72rem;
            font-weight: 700;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        /* ==================== HERO BANNER ==================== */
        .ts-hero {
            background: linear-gradient(125deg, #24195E 0%, #3E2899 52%, #6C4BF4 100%);
            border-radius: 14px;
            padding: 1.45rem 1.85rem;
            margin-bottom: 1.25rem;
            box-shadow: 0 10px 28px -8px rgba(79, 70, 229, 0.38);
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 1.5rem;
            position: relative;
            overflow: hidden;
        }
        .ts-hero-content {
            flex: 1 1 420px;
            min-width: 260px;
            z-index: 1;
        }
        .ts-hero-tag-row {
            display: flex;
            align-items: center;
            gap: 0.65rem;
            margin-bottom: 0.5rem;
            flex-wrap: wrap;
        }
        .ts-hero-pill-tag {
            background: rgba(255, 255, 255, 0.16);
            color: #FFFFFF;
            font-size: 0.68rem;
            font-weight: 700;
            padding: 0.2rem 0.6rem;
            border-radius: 9999px;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            border: 1px solid rgba(255, 255, 255, 0.22);
        }
        .ts-hero-sub-tag {
            color: #DDD6FE;
            font-size: 0.78rem;
            font-weight: 500;
        }
        .ts-hero-title {
            color: #FFFFFF !important;
            font-size: 1.75rem !important;
            font-weight: 800 !important;
            margin: 0 !important;
            line-height: 1.2 !important;
            letter-spacing: -0.025em;
        }
        .ts-hero-desc {
            color: #E0E7FF !important;
            font-size: 0.88rem !important;
            margin: 0.35rem 0 0.85rem 0 !important;
            font-weight: 400;
        }
        .ts-hero-badges {
            display: flex;
            align-items: center;
            gap: 0.6rem;
            flex-wrap: wrap;
        }
        .ts-hero-art {
            flex-shrink: 0;
            display: flex;
            align-items: center;
            justify-content: center;
        }

        /* Pill Badges */
        .ts-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.32rem 0.78rem;
            border-radius: 9999px;
            font-size: 0.76rem;
            font-weight: 600;
            white-space: nowrap;
        }
        .ts-badge-primary {
            background: rgba(255, 255, 255, 0.14);
            color: #FFFFFF;
            border: 1px solid rgba(255, 255, 255, 0.25);
        }
        .ts-badge-success {
            background: rgba(22, 163, 74, 0.22);
            color: #DCFCE7;
            border: 1px solid rgba(74, 222, 128, 0.45);
        }
        .ts-badge-warning {
            background: rgba(245, 158, 11, 0.16);
            color: #92400E;
            border: 1px solid rgba(245, 158, 11, 0.4);
        }
        .ts-badge-danger {
            background: rgba(239, 68, 68, 0.22);
            color: #FECACA;
            border: 1px solid rgba(248, 113, 113, 0.45);
        }
        .ts-badge-light-primary {
            background: #EEF2FF;
            color: #4338CA;
            border: 1px solid #C7D2FE;
        }
        .ts-badge-light-success {
            background: #DCFCE7;
            color: #15803D;
            border: 1px solid #86EFAC;
        }

        /* ==================== WORKFLOW STEPPER CARDS ==================== */
        .ts-workflow-grid {
            display: grid;
            grid-template-columns: repeat(4, minmax(0, 1fr));
            gap: 0.85rem;
            margin-bottom: 1.5rem;
        }
        .ts-step-card {
            background: #FFFFFF;
            border: 1px solid var(--ts-border);
            border-radius: 12px;
            padding: 0.9rem 1rem;
            box-shadow: var(--ts-shadow-sm);
            display: flex;
            align-items: center;
            gap: 0.75rem;
            transition: all 0.2s ease;
        }
        .ts-step-card:hover {
            border-color: var(--ts-primary);
            box-shadow: var(--ts-shadow-hover);
            transform: translateY(-2px);
        }
        .ts-step-icon {
            width: 38px;
            height: 38px;
            border-radius: 10px;
            background: #EEF2FF;
            color: #6C4BF4;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }
        .ts-step-title {
            font-size: 0.86rem;
            font-weight: 700;
            color: #111827;
            line-height: 1.25;
        }
        .ts-step-desc {
            font-size: 0.75rem;
            color: #64748B;
            margin-top: 0.15rem;
            line-height: 1.3;
        }

        /* ==================== KPI METRIC CARDS ==================== */
        .ts-metric-card {
            background: var(--ts-bg-card);
            border: 1px solid var(--ts-border);
            border-radius: 14px;
            padding: 1.25rem 1.35rem;
            box-shadow: var(--ts-shadow-sm);
            transition: all 0.2s ease;
            position: relative;
            overflow: hidden;
        }
        .ts-metric-card:hover {
            transform: translateY(-2px);
            border-color: var(--ts-primary);
            box-shadow: var(--ts-shadow-hover);
        }
        .ts-metric-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0;
            height: 3px;
            background: linear-gradient(90deg, #6C4BF4, #4F46E5);
        }
        .ts-metric-top {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.4rem;
        }
        .ts-metric-icon {
            width: 36px;
            height: 36px;
            border-radius: 10px;
            background: #EEF2FF;
            color: #6C4BF4;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.05rem;
        }
        .ts-metric-value {
            font-size: 1.85rem;
            font-weight: 800;
            color: var(--ts-text-main);
            line-height: 1.1;
            font-feature-settings: "tnum";
        }
        .ts-metric-title {
            font-size: 0.74rem;
            font-weight: 700;
            color: var(--ts-text-muted);
            text-transform: uppercase;
            letter-spacing: 0.06em;
            margin-top: 0.35rem;
        }
        .ts-metric-subtext {
            font-size: 0.76rem;
            color: var(--ts-text-muted);
            margin-top: 0.25rem;
        }

        /* ==================== SECTION HEADERS & CARDS ==================== */
        .ts-section-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-top: 0.25rem;
            margin-bottom: 1rem;
            padding-bottom: 0.6rem;
            border-bottom: 1px solid var(--ts-border);
        }
        .ts-section-title {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--ts-text-main);
            letter-spacing: -0.015em;
            display: flex;
            align-items: center;
            gap: 0.55rem;
        }
        .ts-panel-card {
            background: #FFFFFF;
            border: 1px solid var(--ts-border);
            border-radius: 12px;
            padding: 1.15rem 1.25rem;
            box-shadow: var(--ts-shadow-sm);
            margin-bottom: 0.85rem;
        }
        .ts-candidate-card {
            background: #FFFFFF;
            border: 1px solid var(--ts-border);
            border-radius: 14px;
            padding: 1.25rem 1.35rem;
            margin-bottom: 1rem;
            box-shadow: var(--ts-shadow-sm);
            transition: all 0.2s ease;
        }
        .ts-candidate-card:hover {
            border-color: var(--ts-primary);
            box-shadow: var(--ts-shadow-hover);
        }
        .ts-avatar {
            width: 42px;
            height: 42px;
            border-radius: 10px;
            background: linear-gradient(135deg, #6C4BF4 0%, #4F46E5 100%);
            color: #FFFFFF;
            font-weight: 700;
            font-size: 0.95rem;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
        }
        .ts-skill-pill {
            background: var(--ts-pill-bg);
            color: var(--ts-pill-text);
            padding: 0.22rem 0.6rem;
            border-radius: 6px;
            font-size: 0.74rem;
            font-weight: 600;
            display: inline-block;
            margin-right: 0.35rem;
            margin-bottom: 0.35rem;
            border: 1px solid var(--ts-pill-border);
        }
        .ts-empty-state {
            text-align: center;
            padding: 3rem 1.5rem;
            background: #FFFFFF;
            border: 1px dashed #CBD5E1;
            border-radius: 14px;
            margin: 1.25rem 0;
        }
        .ts-empty-icon {
            font-size: 2.6rem;
            margin-bottom: 0.75rem;
            display: inline-block;
        }
        .ts-empty-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #111827;
            margin-bottom: 0.35rem;
        }
        .ts-empty-desc {
            font-size: 0.9rem;
            color: #64748B;
            max-width: 460px;
            margin: 0 auto;
            line-height: 1.5;
        }

        /* Amber Warning Banner */
        .ts-amber-banner {
            background: #FEF3C7;
            border: 1px solid #F59E0B;
            border-radius: 10px;
            padding: 0.75rem 1rem;
            color: #92400E;
            font-size: 0.88rem;
            font-weight: 500;
            display: flex;
            align-items: center;
            gap: 0.6rem;
            margin-bottom: 1rem;
        }

        /* ==================== NATIVE STREAMLIT WIDGET POLISH ==================== */
        .main .stButton > button {
            border-radius: 9px !important;
            font-weight: 600 !important;
            font-size: 0.875rem !important;
            transition: all 0.16s ease !important;
        }
        .main .stButton > button[kind="primary"] {
            background: linear-gradient(135deg, #6C4BF4 0%, #4F46E5 100%) !important;
            color: #FFFFFF !important;
            border: none !important;
            box-shadow: 0 4px 12px rgba(108, 75, 244, 0.28) !important;
        }
        .main .stButton > button[kind="primary"]:hover:not(:disabled) {
            transform: translateY(-1px);
            box-shadow: 0 6px 18px rgba(108, 75, 244, 0.4) !important;
        }
        .main .stButton > button[kind="primary"]:disabled {
            background: #E2E8F0 !important;
            color: #64748B !important;
            box-shadow: none !important;
            opacity: 1 !important;
        }
        .main .stButton > button[kind="secondary"] {
            background: #FFFFFF !important;
            color: #111827 !important;
            border: 1px solid #CBD5E1 !important;
        }
        .main .stButton > button[kind="secondary"]:hover {
            border-color: #6C4BF4 !important;
            color: #6C4BF4 !important;
            background: #F5F3FF !important;
        }

        /* File Uploader Dropzone */
        [data-testid="stFileUploaderDropzone"] {
            background: #FFFFFF !important;
            border: 2px dashed #A5B4FC !important;
            border-radius: 12px !important;
            padding: 1.5rem !important;
            transition: all 0.2s ease !important;
        }
        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: #6C4BF4 !important;
            background: #FAF9FF !important;
        }
        [data-testid="stFileUploaderDropzone"] button {
            background: linear-gradient(135deg, #6C4BF4 0%, #4F46E5 100%) !important;
            color: #FFFFFF !important;
            border: none !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
            padding: 0.45rem 1.1rem !important;
        }

        [data-testid="stExpander"] {
            background: #FFFFFF !important;
            border: 1px solid #E2E8F0 !important;
            border-radius: 12px !important;
        }

        /* Responsive Breakpoints */
        @media (max-width: 1024px) {
            .ts-workflow-grid {
                grid-template-columns: repeat(2, minmax(0, 1fr));
            }
            .ts-hero-art {
                display: none;
            }
        }
        @media (max-width: 640px) {
            .ts-workflow-grid {
                grid-template-columns: 1fr;
            }
            .main .block-container {
                padding-left: 1rem !important;
                padding-right: 1rem !important;
            }
        }
    </style>"""
    return css.replace("</style>", f"{sidebar_icon_css}\n</style>")
