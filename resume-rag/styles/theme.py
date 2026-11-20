"""
Enterprise SaaS theme, design tokens, and CSS styling for TalentSync AI.
Supports modern typography, glassmorphism, responsive cards, and clean dark/light UI.
"""

def get_custom_css() -> str:
    return """
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

        /* Root CSS Variables */
        :root {
            --primary-50: #eef2ff;
            --primary-100: #e0e7ff;
            --primary-500: #6366f1;
            --primary-600: #4f46e5;
            --primary-700: #4338ca;
            --accent-emerald: #10b981;
            --accent-amber: #f59e0b;
            --accent-rose: #f43f5e;
            --accent-cyan: #06b6d4;
            --bg-dark-base: #090d16;
            --bg-dark-card: #111827;
            --bg-dark-card-hover: #1f2937;
            --border-dark: #1f293d;
            --border-dark-highlight: #374151;
            --text-primary: #f9fafb;
            --text-secondary: #9ca3af;
            --text-muted: #6b7280;
        }

        html, body, [class*="css"], .stApp {
            font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
            letter-spacing: -0.01em;
        }

        code, pre {
            font-family: 'JetBrains Mono', monospace !important;
        }

        /* Top Enterprise SaaS Header */
        .ts-header {
            background: linear-gradient(135deg, rgba(30, 27, 75, 0.95) 0%, rgba(15, 23, 42, 0.98) 100%);
            border: 1px solid rgba(99, 102, 241, 0.25);
            border-radius: 18px;
            padding: 1.75rem 2.25rem;
            margin-bottom: 2rem;
            box-shadow: 0 10px 30px -10px rgba(15, 23, 42, 0.5), 0 0 20px rgba(99, 102, 241, 0.1);
            display: flex;
            align-items: center;
            justify-content: space-between;
            backdrop-filter: blur(12px);
        }

        .ts-header h1 {
            color: #ffffff !important;
            font-size: 2.1rem !important;
            font-weight: 800 !important;
            margin: 0 !important;
            letter-spacing: -0.03em;
            background: linear-gradient(135deg, #ffffff 0%, #cbd5e1 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .ts-header p {
            color: #94a3b8 !important;
            font-size: 0.98rem !important;
            margin: 0.35rem 0 0 0 !important;
            font-weight: 400;
        }

        /* Pill Badge */
        .ts-badge {
            display: inline-flex;
            align-items: center;
            gap: 0.4rem;
            padding: 0.35rem 0.85rem;
            border-radius: 9999px;
            font-size: 0.78rem;
            font-weight: 600;
            letter-spacing: 0.02em;
        }

        .ts-badge-primary {
            background: rgba(99, 102, 241, 0.15);
            color: #a5b4fc;
            border: 1px solid rgba(99, 102, 241, 0.35);
        }

        .ts-badge-success {
            background: rgba(16, 185, 129, 0.15);
            color: #6ee7b7;
            border: 1px solid rgba(16, 185, 129, 0.35);
        }

        .ts-badge-warning {
            background: rgba(245, 158, 11, 0.15);
            color: #fcd34d;
            border: 1px solid rgba(245, 158, 11, 0.35);
        }

        .ts-badge-danger {
            background: rgba(244, 63, 94, 0.15);
            color: #fda4af;
            border: 1px solid rgba(244, 63, 94, 0.35);
        }

        /* Metric Card Grid */
        .ts-metric-card {
            background: linear-gradient(180deg, #131c2e 0%, #0d1522 100%);
            border: 1px solid #1f2d45;
            border-radius: 14px;
            padding: 1.4rem 1.5rem;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
            transition: all 0.25s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
        }

        .ts-metric-card:hover {
            transform: translateY(-3px);
            border-color: #6366f1;
            box-shadow: 0 12px 25px -5px rgba(99, 102, 241, 0.25);
        }

        .ts-metric-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 3px;
            background: linear-gradient(90deg, #6366f1, #818cf8);
            opacity: 0;
            transition: opacity 0.2s ease;
        }

        .ts-metric-card:hover::before {
            opacity: 1;
        }

        .ts-metric-value {
            font-size: 2.2rem;
            font-weight: 800;
            color: #f8fafc;
            line-height: 1.1;
            letter-spacing: -0.02em;
            font-feature-settings: "tnum";
        }

        .ts-metric-title {
            font-size: 0.76rem;
            font-weight: 700;
            color: #94a3b8;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            margin-top: 0.4rem;
        }

        .ts-metric-subtext {
            font-size: 0.78rem;
            color: #64748b;
            margin-top: 0.4rem;
        }

        /* Section Headings */
        .ts-section-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-top: 1rem;
            margin-bottom: 1.25rem;
            padding-bottom: 0.6rem;
            border-bottom: 1px solid rgba(255, 255, 255, 0.06);
        }

        .ts-section-title {
            font-size: 1.35rem;
            font-weight: 700;
            color: #ffffff;
            letter-spacing: -0.02em;
            display: flex;
            align-items: center;
            gap: 0.6rem;
        }

        /* Candidate Card */
        .ts-candidate-card {
            background: #111827;
            border: 1px solid #1f2937;
            border-radius: 14px;
            padding: 1.5rem;
            margin-bottom: 1.25rem;
            transition: all 0.2s ease;
        }

        .ts-candidate-card:hover {
            border-color: #4b5563;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
        }

        /* Skill Pills */
        .ts-skill-pill {
            background: rgba(30, 41, 59, 0.85);
            color: #cbd5e1;
            padding: 0.25rem 0.65rem;
            border-radius: 6px;
            font-size: 0.76rem;
            font-weight: 600;
            display: inline-block;
            margin-right: 0.35rem;
            margin-bottom: 0.35rem;
            border: 1px solid rgba(71, 85, 105, 0.4);
            transition: all 0.15s ease;
        }

        .ts-skill-pill:hover {
            background: rgba(99, 102, 241, 0.2);
            color: #e0e7ff;
            border-color: rgba(99, 102, 241, 0.5);
        }

        /* Chat bubbles */
        .chat-bubble-user {
            background: linear-gradient(135deg, #4338ca 0%, #3730a3 100%);
            color: #ffffff;
            border-radius: 16px 16px 4px 16px;
            padding: 1rem 1.25rem;
            margin-bottom: 0.75rem;
            box-shadow: 0 4px 12px rgba(67, 56, 202, 0.25);
        }

        .chat-bubble-assistant {
            background: #1e293b;
            color: #f1f5f9;
            border: 1px solid #334155;
            border-radius: 16px 16px 16px 4px;
            padding: 1.2rem 1.4rem;
            margin-bottom: 1rem;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.2);
        }

        /* Quick prompt button chips */
        .stButton>button[kind="secondary"] {
            border-radius: 8px;
            font-weight: 500;
            transition: all 0.2s ease;
        }

        /* Empty state container */
        .ts-empty-state {
            text-align: center;
            padding: 3.5rem 2rem;
            background: rgba(17, 24, 39, 0.6);
            border: 1px dashed #374151;
            border-radius: 16px;
            margin: 1.5rem 0;
        }

        .ts-empty-icon {
            font-size: 3rem;
            margin-bottom: 1rem;
            display: inline-block;
            filter: drop-shadow(0 4px 10px rgba(99, 102, 241, 0.3));
        }

        .ts-empty-title {
            font-size: 1.2rem;
            font-weight: 700;
            color: #f3f4f6;
            margin-bottom: 0.4rem;
        }

        .ts-empty-desc {
            font-size: 0.92rem;
            color: #9ca3af;
            max-width: 480px;
            margin: 0 auto 1.5rem auto;
            line-height: 1.5;
        }
    </style>
    """
