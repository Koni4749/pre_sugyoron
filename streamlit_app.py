import html
import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="▪",
    layout="centered",
    initial_sidebar_state="collapsed",
)

if "theme_mode" not in st.session_state:
    st.session_state.theme_mode = "light"

THEMES = {
    "light": {
        "bg": "#F6F4EF",
        "surface": "#FFFFFF",
        "surface_alt": "#ECE8DF",
        "ink": "#181715",
        "muted": "#524E47",
        "border": "#D4CFC4",
        "border_strong": "#6E685F",
        "accent": "#B83B1D",
        "accent_ink": "#FFFFFF",
        "shadow": "0 6px 20px rgba(24, 23, 21, 0.05)",
    },
    "dark": {
        "bg": "#141517",
        "surface": "#1D1F23",
        "surface_alt": "#26292F",
        "ink": "#F2EFE9",
        "muted": "#B5B0A6",
        "border": "#363940",
        "border_strong": "#8E8A80",
        "accent": "#E86A4A",
        "accent_ink": "#141517",
        "shadow": "0 8px 24px rgba(0, 0, 0, 0.32)",
    },
}

STACK_ITEMS = [
    ("Python", "스크립트·범용", "수치 계산과 자동화 스크립트 작성"),
    ("JavaScript", "웹", "브라우저 인터랙션과 프론트엔드 구현"),
    ("TypeScript", "웹", "정적 타입 기반 웹 애플리케이션 구성"),
    ("Node.js", "웹", "자바스크립트 런타임 및 경량 서버 작업"),
    ("C++", "시스템", "저수준 메모리 제어와 알고리즘 구현"),
    ("Rust", "시스템", "안전한 시스템 프로그래밍과 성능 중심 도구"),
]


def inject_styles(t: dict[str, str]) -> None:
    st.markdown(
        f"""
        <style>
        :root {{
            --bg: {t['bg']};
            --surface: {t['surface']};
            --surface-alt: {t['surface_alt']};
            --ink: {t['ink']};
            --muted: {t['muted']};
            --border: {t['border']};
            --border-strong: {t['border_strong']};
            --accent: {t['accent']};
            --accent-ink: {t['accent_ink']};
            --shadow: {t['shadow']};
            --font-sans: 'Pretendard Variable', 'Pretendard', 'Apple SD Gothic Neo', 'Malgun Gothic', sans-serif;
            --font-serif: 'Noto Serif KR', 'MaruBuri', 'Batang', Georgia, serif;
            --font-mono: 'IBM Plex Mono', 'D2Coding', 'Consolas', monospace;
        }}

        /* Remove default Streamlit chrome so only the minimal About page renders. */
        #MainMenu, footer, [data-testid="stSidebarNav"], [data-testid="collapsedControl"] {{
            display: none !important;
        }}
        header[data-testid="stHeader"] {{
            background: transparent !important;
            height: 0 !important;
            min-height: 0 !important;
        }}

        html, body, .stApp {{
            background-color: var(--bg) !important;
            color: var(--ink) !important;
            font-family: var(--font-sans) !important;
            overflow-x: hidden;
        }}

        .block-container {{
            max-width: 780px !important;
            padding: 2rem clamp(1rem, 3.5vw, 2rem) 4rem !important;
        }}

        a[href], button:not(:disabled), summary, select:not(:disabled),
        label[for], label:has(input:not(:disabled)),
        input[type="checkbox"]:not(:disabled), input[type="radio"]:not(:disabled),
        [role="button"]:not([aria-disabled="true"]), [role="tab"]:not([aria-disabled="true"]) {{
            cursor: pointer !important;
        }}
        :disabled, [aria-disabled="true"] {{
            cursor: not-allowed !important;
        }}

        *:focus-visible {{
            outline: 2px solid var(--accent) !important;
            outline-offset: 2px !important;
        }}

        .brand-label {{
            display: inline-flex;
            align-items: center;
            gap: 0.55rem;
            font-family: var(--font-mono);
            font-size: 0.9rem;
            font-weight: 600;
            color: var(--ink);
            letter-spacing: 0.01em;
        }}

        .divider-line {{
            border-bottom: 1px solid var(--border);
            margin: 0.75rem 0 2.5rem 0;
        }}

        .page-title {{
            font-family: var(--font-serif) !important;
            font-size: clamp(2rem, 4.5vw, 3rem) !important;
            line-height: 1.2 !important;
            letter-spacing: -0.03em !important;
            font-weight: 700 !important;
            color: var(--ink) !important;
            margin: 0 0 1.1rem 0 !important;
            word-break: keep-all;
        }}

        .page-lead {{
            font-size: clamp(1rem, 1.3vw, 1.08rem);
            line-height: 1.75;
            color: var(--muted);
            max-width: 56ch;
            margin: 0 0 2.25rem 0;
            word-break: keep-all;
        }}

        .meta-strip {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(min(100%, 200px), 1fr));
            gap: 0.9rem;
            margin-bottom: 2.75rem;
        }}

        .meta-cell {{
            background-color: var(--surface);
            border: 1px solid var(--border-strong);
            border-radius: 8px;
            padding: 1rem 1.15rem;
            box-shadow: var(--shadow);
        }}

        .meta-key {{
            font-family: var(--font-mono);
            font-size: 0.78rem;
            color: var(--muted);
            margin-bottom: 0.35rem;
        }}

        .meta-val {{
            font-size: 1.05rem;
            font-weight: 600;
            color: var(--ink);
            word-break: keep-all;
        }}

        .section-head {{
            display: flex;
            align-items: baseline;
            justify-content: space-between;
            gap: 0.75rem;
            border-top: 1px solid var(--border-strong);
            padding-top: 1.15rem;
            margin: 2.5rem 0 1.25rem 0;
            flex-wrap: wrap;
        }}

        .section-title {{
            font-family: var(--font-serif) !important;
            font-size: clamp(1.25rem, 2vw, 1.55rem) !important;
            line-height: 1.3 !important;
            letter-spacing: -0.02em !important;
            color: var(--ink) !important;
            margin: 0 !important;
            word-break: keep-all;
        }}

        .section-count {{
            font-family: var(--font-mono);
            font-size: 0.84rem;
            color: var(--muted);
            font-variant-numeric: tabular-nums;
        }}

        .stack-table {{
            background-color: var(--surface);
            border: 1px solid var(--border-strong);
            border-radius: 8px;
            overflow: hidden;
        }}

        .stack-row {{
            display: grid;
            grid-template-columns: minmax(110px, 140px) minmax(90px, 120px) 1fr;
            gap: 0.75rem;
            align-items: baseline;
            padding: 0.9rem 1.15rem;
            border-bottom: 1px solid var(--border);
        }}

        .stack-row:last-child {{
            border-bottom: none;
        }}

        .stack-name {{
            font-family: var(--font-mono);
            font-size: 0.95rem;
            font-weight: 600;
            color: var(--ink);
        }}

        .stack-cat {{
            font-size: 0.82rem;
            font-weight: 600;
            color: var(--accent);
            word-break: keep-all;
        }}

        .stack-desc {{
            font-size: 0.92rem;
            line-height: 1.55;
            color: var(--muted);
            word-break: keep-all;
        }}

        .site-footer {{
            margin-top: 3.5rem;
            padding-top: 1.1rem;
            border-top: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 0.5rem;
            font-size: 0.85rem;
            color: var(--muted);
        }}

        /* Enforce 44px minimum touch targets and crisp contrast on Streamlit widgets. */
        .stButton > button {{
            min-height: 44px !important;
            border-radius: 6px !important;
            border: 1px solid var(--border-strong) !important;
            background-color: var(--surface) !important;
            color: var(--ink) !important;
            font-weight: 600 !important;
            font-size: 0.88rem !important;
            padding: 0.45rem 0.9rem !important;
            transition: background-color 140ms ease, border-color 140ms ease !important;
        }}

        .stButton > button:hover {{
            border-color: var(--accent) !important;
            background-color: var(--surface-alt) !important;
        }}

        div[data-testid="stRadio"] > div {{
            gap: 0.5rem !important;
            flex-wrap: wrap !important;
        }}

        div[data-testid="stRadio"] label {{
            min-height: 44px !important;
            padding: 0.45rem 0.9rem !important;
            background-color: var(--surface) !important;
            border: 1px solid var(--border-strong) !important;
            border-radius: 6px !important;
            color: var(--ink) !important;
            display: inline-flex !important;
            align-items: center !important;
        }}

        div[data-testid="stRadio"] label p {{
            color: var(--ink) !important;
            font-size: 0.9rem !important;
            font-weight: 500 !important;
        }}

        @media (max-width: 720px) {{
            .block-container {{
                padding: 1.25rem 1rem 3rem !important;
            }}
            .stack-row {{
                grid-template-columns: 1fr;
                gap: 0.25rem;
            }}
        }}

        @media (prefers-reduced-motion: reduce) {{
            *, *::before, *::after {{
                animation-duration: 0.01ms !important;
                animation-iteration-count: 1 !important;
                transition-duration: 0.01ms !important;
                scroll-behavior: auto !important;
            }}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


theme = THEMES[st.session_state.theme_mode]
inject_styles(theme)

# Top bar with minimal geometric mark and light/dark mode switch.
bar_left, bar_right = st.columns([5, 2], vertical_alignment="center")
with bar_left:
    st.markdown(
        f"""
        <div class="brand-label">
            <svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" focusable="false">
                <rect x="1.5" y="1.5" width="13" height="13" rx="2" fill="none" stroke="{theme['ink']}" stroke-width="1.5"/>
                <rect x="5.5" y="5.5" width="5" height="5" fill="{theme['accent']}"/>
            </svg>
            <span>ABOUT</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
with bar_right:
    toggle_label = "라이트 모드" if st.session_state.theme_mode == "dark" else "다크 모드"
    if st.button(toggle_label, use_container_width=True, key="theme_toggle_btn"):
        st.session_state.theme_mode = "light" if st.session_state.theme_mode == "dark" else "dark"
        st.rerun()

st.markdown('<div class="divider-line"></div>', unsafe_allow_html=True)

st.markdown(
    """
    <h1 class="page-title">수학 전공 · 개발 노트</h1>
    <p class="page-lead">
        별도의 경력이나 프로젝트 목록 없이 전공과 사용 언어만 간략히 남겨 둔 페이지입니다.
        외부 링크와 개인 연락처는 포함하지 않습니다.
    </p>
    <div class="meta-strip">
        <div class="meta-cell">
            <div class="meta-key">MAJOR</div>
            <div class="meta-val">수학 전공</div>
        </div>
        <div class="meta-cell">
            <div class="meta-key">PRIMARY LANGUAGES</div>
            <div class="meta-val">Python · JS/TS · C++ · Rust</div>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

categories = ["전체", "스크립트·범용", "웹", "시스템"]
st.markdown(
    """
    <div class="section-head">
        <h2 class="section-title">사용 기술 스택</h2>
        <span class="section-count">총 6개 항목</span>
    </div>
    """,
    unsafe_allow_html=True,
)

selected_cat = st.radio(
    "기술 스택 분류",
    categories,
    horizontal=True,
    label_visibility="collapsed",
    key="stack_filter",
)

filtered = [item for item in STACK_ITEMS if selected_cat == "전체" or item[1] == selected_cat]

rows_html = "".join(
    f"""
    <div class="stack-row">
        <div class="stack-name">{html.escape(name)}</div>
        <div class="stack-cat">{html.escape(cat)}</div>
        <div class="stack-desc">{html.escape(desc)}</div>
    </div>
    """
    for name, cat, desc in filtered
)

st.markdown(f'<div class="stack-table">{rows_html}</div>', unsafe_allow_html=True)

st.markdown(
    """
    <footer class="site-footer">
        <span>간이 소개 페이지</span>
        <span>개인정보 미포함</span>
    </footer>
    """,
    unsafe_allow_html=True,
)
