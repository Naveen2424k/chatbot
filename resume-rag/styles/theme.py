"""
Enterprise SaaS theme, design tokens, and CSS styling for TalentSync AI.
Supports both Dark and Light modes, custom sidebar navigation pills, glassmorphic cards,
and polished Streamlit widget overrides.
"""


def get_custom_css(theme_mode: str = "dark") -> str:
    is_light = theme_mode == "light"

    if is_light:
        tokens = """
            --ts-bg-app: #f8fafc;
            --ts-bg-sidebar: #ffffff;
            --ts-bg-card: #ffffff;
            --ts-bg-card-alt: #f1f5f9;
            --ts-bg-header: linear-gradient(135deg, #1e1b4b 0%, #312e81 100%);
            --ts-border: #cbd5e1;
            --ts-border-hover: #6366f1;
            --ts-text-main: #0f172a;
            --ts-text-sub: #334155;
            --ts-text-muted: #64748b;
            --ts-pill-bg: #f1f5f9;
            --ts-pill-text: #1e293b;
            --ts-pill-border: #cbd5e1;
            --ts-nav-hover: rgba(99, 102, 241, 0.08);
            --ts-nav-active-bg: linear-gradient(90deg, rgba(99, 102, 241, 0.16) 0%, rgba(99, 102, 241, 0.05) 100%);
            --ts-nav-active-text: #4338ca;
            --ts-shadow-card: 0 4px 16px -2px rgba(15, 23, 42, 0.06), 0 1px 3px rgba(15, 23, 42, 0.04);
            --ts-shadow-hover: 0 12px 24px -4px rgba(99, 102, 241, 0.18);
            --ts-empty-bg: #f1f5f9;
        """
        light_overrides = """
        /* Light Mode: Force high-contrast dark slate text across all Streamlit Emotion widgets */
        [data-testid="stAppViewContainer"], .stApp {
            color-scheme: light !important;
            color: #0f172a !important;
        }
        /* Global text reset for Light Mode main area & sidebar */
        [data-testid="stSidebar"] p,
        [data-testid="stSidebar"] span,
        [data-testid="stSidebar"] label,
        [data-testid="stSidebar"] div[data-testid="stMarkdownContainer"] *,
        [data-testid="stMainBlockContainer"] p,
        [data-testid="stMainBlockContainer"] span,
        [data-testid="stMainBlockContainer"] label,
        [data-testid="stMainBlockContainer"] small,
        [data-testid="stMainBlockContainer"] li,
        [data-testid="stMainBlockContainer"] h1,
        [data-testid="stMainBlockContainer"] h2,
        [data-testid="stMainBlockContainer"] h3,
        [data-testid="stMainBlockContainer"] h4,
        [data-testid="stWidgetLabel"] * {
            color: #0f172a !important;
        }
        /* Preserve intentional white / colored text on dark-indigo hero header, primary buttons, avatars & badges */
        .ts-header, .ts-header * {
            color: #f8fafc !important;
        }
        .ts-header .ts-badge-primary { color: #c7d2fe !important; }
        .ts-header .ts-badge-success { color: #6ee7b7 !important; }
        .ts-header .ts-badge-warning { color: #fcd34d !important; }
        .ts-header .ts-badge-danger { color: #fda4af !important; }
        .ts-avatar, .ts-avatar * {
            color: #ffffff !important;
        }
        .stButton > button[kind="primary"],
        .stButton > button[kind="primary"] * {
            color: #ffffff !important;
        }
        /* File Uploader Dropzone in Light Mode */
        [data-testid="stFileUploaderDropzone"] {
            background: #ffffff !important;
            border: 2px dashed #6366f1 !important;
            color: #0f172a !important;
        }
        [data-testid="stFileUploaderDropzone"] * {
            color: #334155 !important;
        }
        [data-testid="stFileUploaderDropzone"] button {
            background: #eef2ff !important;
            color: #4338ca !important;
            border: 1px solid #c7d2fe !important;
        }
        [data-testid="stFileUploaderDropzone"] button * {
            color: #4338ca !important;
        }
        /* Secondary & Download Buttons in Light Mode */
        .stButton > button[kind="secondary"],
        .stDownloadButton > button {
            background: #ffffff !important;
            color: #0f172a !important;
            border: 1px solid #cbd5e1 !important;
        }
        .stButton > button[kind="secondary"] *,
        .stDownloadButton > button * {
            color: #0f172a !important;
        }
        .stButton > button[kind="secondary"]:hover {
            border-color: #6366f1 !important;
            background: #eef2ff !important;
        }
        .stButton > button[kind="secondary"]:hover * {
            color: #4338ca !important;
        }
        /* Alerts (Warning, Info, Success, Error) in Light Mode */
        [data-testid="stAlert"] {
            background-color: #fef3c7 !important;
            border: 1px solid #f59e0b !important;
        }
        [data-testid="stAlert"] * {
            color: #78350f !important;
        }
        /* Inputs, Selectboxes, Textareas in Light Mode */
        [data-baseweb="select"] > div,
        [data-baseweb="input"] > div,
        [data-baseweb="textarea"] > div,
        [data-baseweb="input"] input,
        [data-baseweb="textarea"] textarea {
            background-color: #ffffff !important;
            color: #0f172a !important;
            border-color: #cbd5e1 !important;
        }
        """
    else:
        tokens = """
            --ts-bg-app: #090d16;
            --ts-bg-sidebar: #0d121f;
            --ts-bg-card: #111827;
            --ts-bg-card-alt: #0f172a;
            --ts-bg-header: linear-gradient(135deg, rgba(30, 27, 75, 0.96) 0%, rgba(15, 23, 42, 0.98) 100%);
            --ts-border: #1f293d;
            --ts-border-hover: #6366f1;
            --ts-text-main: #f8fafc;
            --ts-text-sub: #cbd5e1;
            --ts-text-muted: #94a3b8;
            --ts-pill-bg: rgba(30, 41, 59, 0.85);
            --ts-pill-text: #e2e8f0;
            --ts-pill-border: rgba(71, 85, 105, 0.45);
            --ts-nav-hover: rgba(99, 102, 241, 0.12);
            --ts-nav-active-bg: linear-gradient(90deg, rgba(99, 102, 241, 0.24) 0%, rgba(79, 70, 229, 0.08) 100%);
            --ts-nav-active-text: #e0e7ff;
            --ts-shadow-card: 0 4px 20px rgba(0, 0, 0, 0.25);
            --ts-shadow-hover: 0 12px 28px -5px rgba(99, 102, 241, 0.25);
            --ts-empty-bg: rgba(17, 24, 39, 0.65);
        """
        light_overrides = """
        [data-testid="stFileUploaderDropzone"] {
            border: 2px dashed rgba(99, 102, 241, 0.45) !important;
            background: rgba(99, 102, 241, 0.04) !important;
        }
        [data-testid="stFileUploaderDropzone"]:hover {
            border-color: #6366f1 !important;
            background: rgba(99, 102, 241, 0.08) !important;
        }
        """

    return f"""<style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

        :root {{
            --primary-500: #6366f1;
            --primary-600: #4f46e5;
            --accent-emerald: #10b981;
            --accent-amber: #f59e0b;
            --accent-rose: #f43f5e;
            {tokens}
        }}

        html, body, [class*="css"], .stApp {{
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
            letter-spacing: -0.01em;
            background-color: var(--ts-bg-app) !important;
            color: var(--ts-text-main) !important;
        }}

        code, pre {{
            font-family: 'JetBrains Mono', monospace !important;
        }}

        /* Top Streamlit Header Bar - Make transparent so it matches theme */
        [data-testid="stHeader"] {{
            background: transparent !important;
        }}

        /* Main container spacing & max width */
        .main .block-container {{
            padding-top: 1.5rem !important;
            padding-bottom: 3rem !important;
            max-width: 1420px !important;
        }}

        /* Hide noisy Streamlit deploy button & footer */
        #MainMenu {{visibility: hidden;}}
        footer {{visibility: hidden;}}
        [data-testid="stAppDeployButton"] {{display: none;}}

        /* Custom Scrollbars */
        ::-webkit-scrollbar {{
            width: 6px;
            height: 6px;
        }}
        ::-webkit-scrollbar-track {{
            background: transparent;
        }}
        ::-webkit-scrollbar-thumb {{
            background: rgba(148, 163, 184, 0.28);
            border-radius: 9999px;
        }}
        ::-webkit-scrollbar-thumb:hover {{
            background: rgba(99, 102, 241, 0.6);
        }}

        /* Sidebar Styling */
        [data-testid="stSidebar"] {{
            background-color: var(--ts-bg-sidebar) !important;
            border-right: 1px solid var(--ts-border) !important;
        }}
        [data-testid="stSidebar"] .stButton > button {{
            justify-content: flex-start !important;
            text-align: left !important;
            padding: 0.52rem 0.85rem !important;
            font-size: 0.88rem !important;
        }}
        [data-testid="stSidebar"] .stButton > button[kind="secondary"] {{
            background: transparent !important;
            border: 1px solid transparent !important;
            box-shadow: none !important;
        }}
        [data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {{
            background: var(--ts-nav-hover) !important;
            border-color: rgba(99, 102, 241, 0.25) !important;
            transform: translateX(3px);
        }}

        /* Transform Sidebar Radio into Sleek SaaS Nav Pills */
        [data-testid="stSidebar"] div[role="radiogroup"] {{
            gap: 0.22rem !important;
        }}
        [data-testid="stSidebar"] div[role="radiogroup"] > label,
        [data-testid="stSidebar"] label[data-baseweb="radio"] {{
            width: 100% !important;
            padding: 0.55rem 0.85rem !important;
            border-radius: 10px !important;
            margin: 0 !important;
            cursor: pointer !important;
            border: 1px solid transparent !important;
            transition: all 0.18s cubic-bezier(0.4, 0, 0.2, 1) !important;
        }}
        /* Hide native BaseWeb radio circle in sidebar */
        [data-testid="stSidebar"] label[data-baseweb="radio"] > div:first-child,
        [data-testid="stSidebar"] label[data-baseweb="radio"] > div:first-of-type,
        [data-testid="stSidebar"] div[role="radiogroup"] input[type="radio"] {{
            display: none !important;
        }}
        [data-testid="stSidebar"] div[role="radiogroup"] label p {{
            font-size: 0.9rem !important;
            font-weight: 500 !important;
            color: var(--ts-text-sub) !important;
            margin: 0 !important;
        }}
        [data-testid="stSidebar"] label[data-baseweb="radio"]:hover {{
            background: var(--ts-nav-hover) !important;
            transform: translateX(3px);
        }}
        [data-testid="stSidebar"] label[data-baseweb="radio"]:has(input:checked) {{
            background: var(--ts-nav-active-bg) !important;
            border: 1px solid rgba(99, 102, 241, 0.35) !important;
            box-shadow: inset 3px 0 0 #6366f1 !important;
        }}
        [data-testid="stSidebar"] label[data-baseweb="radio"]:has(input:checked) p {{
            color: var(--ts-nav-active-text) !important;
            font-weight: 700 !important;
        }}

        /* Top Enterprise SaaS Header */
        .ts-header {{
            background: var(--ts-bg-header);
            border: 1px solid rgba(99, 102, 241, 0.3);
            border-radius: 18px;
            padding: 1.5rem 2rem;
            margin-bottom: 1.75rem;
            box-shadow: 0 12px 32px -12px rgba(15, 23, 42, 0.35), 0 0 24px rgba(99, 102, 241, 0.12);
            display: flex;
            flex-wrap: wrap;
            gap: 1.25rem;
            align-items: center;
            justify-content: space-between;
            width: 100%;
            box-sizing: border-box;
        }}

        /* Pill Badges */
        .ts-badge {{
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.01em;
            white-space: nowrap;
        }}
        .ts-badge-primary {{
            background: rgba(99, 102, 241, 0.18);
            color: #c7d2fe;
            border: 1px solid rgba(99, 102, 241, 0.4);
        }}
        .ts-badge-success {{
            background: rgba(16, 185, 129, 0.18);
            color: #6ee7b7;
            border: 1px solid rgba(16, 185, 129, 0.4);
        }}
        .ts-badge-warning {{
            background: rgba(245, 158, 11, 0.18);
            color: #fcd34d;
            border: 1px solid rgba(245, 158, 11, 0.4);
        }}
        .ts-badge-danger {{
            background: rgba(244, 63, 94, 0.18);
            color: #fda4af;
            border: 1px solid rgba(244, 63, 94, 0.4);
        }}

        /* KPI Metric Cards */
        .ts-metric-card {{
            background: var(--ts-bg-card);
            border: 1px solid var(--ts-border);
            border-radius: 16px;
            padding: 1.35rem 1.45rem;
            box-shadow: var(--ts-shadow-card);
            transition: all 0.22s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }}
        .ts-metric-card:hover {{
            transform: translateY(-3px);
            border-color: var(--ts-border-hover);
            box-shadow: var(--ts-shadow-hover);
        }}
        .ts-metric-card::before {{
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, #6366f1, #8b5cf6, #06b6d4);
            opacity: 0.8;
        }}
        .ts-metric-top {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 0.45rem;
        }}
        .ts-metric-icon {{
            width: 36px;
            height: 36px;
            border-radius: 10px;
            background: rgba(99, 102, 241, 0.12);
            border: 1px solid rgba(99, 102, 241, 0.25);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.05rem;
        }}
        .ts-metric-value {{
            font-size: 2.05rem;
            font-weight: 800;
            color: var(--ts-text-main);
            line-height: 1.1;
            letter-spacing: -0.02em;
            font-feature-settings: "tnum";
        }}
        .ts-metric-title {{
            font-size: 0.74rem;
            font-weight: 700;
            color: var(--ts-text-muted);
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-top: 0.45rem;
        }}
        .ts-metric-subtext {{
            font-size: 0.78rem;
            color: var(--ts-text-muted);
            margin-top: 0.35rem;
        }}

        /* Section Headings */
        .ts-section-header {{
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-top: 0.5rem;
            margin-bottom: 1.25rem;
            padding-bottom: 0.7rem;
            border-bottom: 1px solid var(--ts-border);
        }}
        .ts-section-title {{
            font-size: 1.35rem;
            font-weight: 800;
            color: var(--ts-text-main);
            letter-spacing: -0.02em;
            display: flex;
            align-items: center;
            gap: 0.6rem;
        }}

        /* Candidate Card */
        .ts-candidate-card {{
            background: var(--ts-bg-card);
            border: 1px solid var(--ts-border);
            border-radius: 16px;
            padding: 1.4rem;
            margin-bottom: 1rem;
            box-shadow: var(--ts-shadow-card);
            transition: all 0.2s ease;
        }}
        .ts-candidate-card:hover {{
            border-color: var(--ts-border-hover);
            box-shadow: var(--ts-shadow-hover);
        }}
        .ts-avatar {{
            width: 44px;
            height: 44px;
            border-radius: 12px;
            background: linear-gradient(135deg, #6366f1 0%, #8b5cf6 100%);
            color: #ffffff;
            font-weight: 800;
            font-size: 1rem;
            display: flex;
            align-items: center;
            justify-content: center;
            flex-shrink: 0;
            box-shadow: 0 4px 12px rgba(99, 102, 241, 0.3);
        }}

        /* Skill Pills */
        .ts-skill-pill {{
            background: var(--ts-pill-bg);
            color: var(--ts-pill-text);
            padding: 0.25rem 0.65rem;
            border-radius: 6px;
            font-size: 0.75rem;
            font-weight: 600;
            display: inline-block;
            margin-right: 0.35rem;
            margin-bottom: 0.35rem;
            border: 1px solid var(--ts-pill-border);
            transition: all 0.15s ease;
        }}
        .ts-skill-pill:hover {{
            background: rgba(99, 102, 241, 0.18);
            color: #6366f1;
            border-color: rgba(99, 102, 241, 0.5);
        }}

        /* Empty state container */
        .ts-empty-state {{
            text-align: center;
            padding: 3.5rem 2rem;
            background: var(--ts-empty-bg);
            border: 1px dashed var(--ts-border);
            border-radius: 18px;
            margin: 1.5rem 0;
        }}
        .ts-empty-icon {{
            font-size: 3rem;
            margin-bottom: 0.9rem;
            display: inline-block;
            filter: drop-shadow(0 4px 12px rgba(99, 102, 241, 0.35));
        }}
        .ts-empty-title {{
            font-size: 1.25rem;
            font-weight: 800;
            color: var(--ts-text-main);
            margin-bottom: 0.45rem;
        }}
        .ts-empty-desc {{
            font-size: 0.92rem;
            color: var(--ts-text-muted);
            max-width: 480px;
            margin: 0 auto 1.25rem auto;
            line-height: 1.55;
        }}

        /* Polish Streamlit Native Buttons, Uploaders, Tabs & Expanders */
        .stButton > button {{
            border-radius: 10px !important;
            font-weight: 600 !important;
            transition: all 0.18s ease !important;
        }}
        .stButton > button[kind="primary"] {{
            background: linear-gradient(135deg, #6366f1 0%, #4f46e5 100%) !important;
            color: #ffffff !important;
            border: none !important;
            box-shadow: 0 4px 14px rgba(99, 102, 241, 0.35) !important;
        }}
        .stButton > button[kind="primary"]:hover {{
            transform: translateY(-1px);
            box-shadow: 0 6px 20px rgba(99, 102, 241, 0.5) !important;
        }}

        [data-testid="stFileUploaderDropzone"] {{
            border-radius: 14px !important;
            padding: 1.25rem !important;
            transition: all 0.2s ease !important;
        }}

        [data-testid="stExpander"] {{
            border: 1px solid var(--ts-border) !important;
            border-radius: 12px !important;
            background: var(--ts-bg-card) !important;
        }}

        button[data-baseweb="tab"] {{
            border-radius: 8px 8px 0 0 !important;
            font-weight: 600 !important;
        }}

        {light_overrides}
    </style>"""
