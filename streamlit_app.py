import html
import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="▪",
    layout="centered",
    initial_sidebar_state="collapsed",
)

THEMES = {
    "light": {
        "bg": "#F4F6F8",
        "surface": "#FFFFFF",
        "surface_alt": "#E8EDF2",
        "ink": "#111820",
        "muted": "#475569",
        "border": "#CBD5E1",
        "border_strong": "#64748B",
        "accent": "#0F766E",
        "accent_ink": "#FFFFFF",
    },
    "dark": {
        "bg": "#0F1419",
        "surface": "#171F26",
        "surface_alt": "#1F2A33",
        "ink": "#EEF2F6",
        "muted": "#A5B4C4",
        "border": "#2B3845",
        "border_strong": "#7B8FA3",
        "accent": "#2DD4BF",
        "accent_ink": "#0F1419",
    },
}

STACK_ITEMS = [
    ("Python", "범용", "수치 계산과 스크립트 작성"),
    ("JavaScript", "웹", "브라우저 인터랙션과 프론트엔드 구현"),
    ("TypeScript", "웹", "정적 타입 기반 웹 코드 작성"),
    ("Node.js", "웹", "자바스크립트 런타임 및 서버 스크립트"),
    ("C++", "시스템", "메모리 제어와 알고리즘 구현"),
    ("Rust", "시스템", "안전한 시스템 프로그래밍과 CLI 도구"),
]


def inject_css(t: dict[str, str]) -> None:
    # Single-line CSS prevents Streamlit's CommonMark parser from treating indented lines as code blocks.
    css_rules = [
        f":root{{--bg:{t['bg']};--surface:{t['surface']};--surface-alt:{t['surface_alt']};--ink:{t['ink']};--muted:{t['muted']};--border:{t['border']};--border-strong:{t['border_strong']};--accent:{t['accent']};--accent-ink:{t['accent_ink']};}}",
        "html,body,.stApp{background-color:var(--bg)!important;color:var(--ink)!important;font-family:'Pretendard','SUIT','Apple SD Gothic Neo','Malgun Gothic',sans-serif!important;overflow-x:hidden;}",
        "header[data-testid='stHeader']{background-color:var(--bg)!important;}",
        ".block-container{max-width:760px!important;padding-top:2.25rem!important;padding-bottom:3.5rem!important;}",
        "h1,h2,h3,p,li,span{word-break:keep-all;}",
        "a[href],button:not(:disabled),summary,select:not(:disabled),label[for],input[type='checkbox']:not(:disabled),[role='tab']:not([aria-disabled='true']){cursor:pointer!important;}",
        "*:focus-visible{outline:2px solid var(--accent)!important;outline-offset:2px!important;}",
        "div[data-testid='stVerticalBlockBorderWrapper']{background-color:var(--surface)!important;border-color:var(--border-strong)!important;border-radius:8px!important;}",
        "button[data-baseweb='tab']{min-height:44px!important;color:var(--muted)!important;font-weight:600!important;}",
        "button[data-baseweb='tab'][aria-selected='true']{color:var(--accent)!important;}",
        "div[data-baseweb='tab-highlight']{background-color:var(--accent)!important;}",
        "div[data-testid='stToggle'] label p{color:var(--ink)!important;font-weight:600!important;font-size:0.9rem!important;}",
        ".stCaptionContainer,small{color:var(--muted)!important;}",
        ".about-title{font-size:clamp(1.85rem,4vw,2.5rem);font-weight:700;letter-spacing:-0.025em;line-height:1.25;margin:0;color:var(--ink);}",
        ".about-lead{font-size:1rem;line-height:1.7;color:var(--muted);margin:0.35rem 0 0 0;}",
        ".meta-label{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.78rem;color:var(--muted);margin-bottom:0.2rem;}",
        ".meta-value{font-size:1.05rem;font-weight:700;color:var(--ink);margin:0;}",
        ".lang-name{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.98rem;font-weight:700;color:var(--ink);}",
        ".lang-tag{display:inline-block;margin-left:0.5rem;padding:0.12rem 0.5rem;border-radius:4px;background-color:var(--surface-alt);color:var(--accent);font-size:0.78rem;font-weight:600;vertical-align:middle;}",
        ".lang-desc{font-size:0.92rem;line-height:1.55;color:var(--muted);margin:0.35rem 0 0 0;}",
        "@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:0.01ms!important;transition-duration:0.01ms!important;}}",
    ]
    st.markdown(f"<style>{''.join(css_rules)}</style>", unsafe_allow_html=True)


def render_stack_list(items: list[tuple[str, str, str]]) -> None:
    for i in range(0, len(items), 2):
        cols = st.columns(2, gap="small")
        for col, (name, category, desc) in zip(cols, items[i : i + 2]):
            with col:
                with st.container(border=True):
                    card_html = (
                        f"<div>"
                        f"<span class='lang-name'>{html.escape(name)}</span>"
                        f"<span class='lang-tag'>{html.escape(category)}</span>"
                        f"<p class='lang-desc'>{html.escape(desc)}</p>"
                        f"</div>"
                    )
                    st.markdown(card_html, unsafe_allow_html=True)


# Top header row using native Streamlit columns and toggle.
head_left, head_right = st.columns([4, 1.4], vertical_alignment="center")
with head_right:
    dark_mode = st.toggle("다크 모드", value=False, key="dark_mode_toggle")

theme = THEMES["dark" if dark_mode else "light"]
inject_css(theme)

with head_left:
    st.markdown("<h1 class='about-title'>About</h1>", unsafe_allow_html=True)

st.markdown(
    "<p class='about-lead'>수학을 전공하며 필요한 도구나 코드를 작성합니다. 별도의 경력이나 프로젝트 목록 없이 전공과 사용 언어만 간략히 남겨 두었습니다.</p>",
    unsafe_allow_html=True,
)

st.write("")

# Core summary block using native bordered container.
with st.container(border=True):
    m1, m2 = st.columns(2, gap="medium")
    with m1:
        st.markdown(
            "<div><div class='meta-label'>MAJOR</div><p class='meta-value'>수학 전공</p></div>",
            unsafe_allow_html=True,
        )
    with m2:
        st.markdown(
            "<div><div class='meta-label'>LANGUAGES &amp; RUNTIME</div><p class='meta-value'>총 6종 (Python · JS/TS · Node.js · C++ · Rust)</p></div>",
            unsafe_allow_html=True,
        )

st.write("")
st.subheader("사용 기술 스택")

# Native Streamlit tabs provide built-in keyboard navigation and clean mobile reflow.
tab_all, tab_web, tab_sys, tab_gen = st.tabs(["전체 (6)", "웹 (3)", "시스템 (2)", "범용 (1)"])

with tab_all:
    render_stack_list(STACK_ITEMS)

with tab_web:
    render_stack_list([item for item in STACK_ITEMS if item[1] == "웹"])

with tab_sys:
    render_stack_list([item for item in STACK_ITEMS if item[1] == "시스템"])

with tab_gen:
    render_stack_list([item for item in STACK_ITEMS if item[1] == "범용"])

st.divider()
st.caption("개인정보 및 외부 링크를 포함하지 않는 간이 소개 페이지입니다.")
