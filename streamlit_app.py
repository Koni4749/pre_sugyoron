import html
import streamlit as st

st.set_page_config(
    page_title="About",
    page_icon="▪",
    layout="wide",
    initial_sidebar_state="expanded",
)

SKILLS = [
    ("Python", "범용", "수치 계산, 데이터 처리, 스크립트 자동화"),
    ("JavaScript", "웹", "브라우저 인터랙션과 프론트엔드 구현"),
    ("TypeScript", "웹", "정적 타입 기반 웹 애플리케이션 개발"),
    ("Node.js", "웹", "자바스크립트 런타임 및 경량 서버 작업"),
    ("C++", "시스템", "메모리 제어와 성능 중심 알고리즘 구현"),
    ("Rust", "시스템", "안전한 시스템 프로그래밍과 CLI 도구 작성"),
]


def inject_css() -> None:
    # Single-line CSS prevents Streamlit's CommonMark parser from turning indented rules into code blocks.
    rules = [
        ":root{--bg:#f1f0ec;--surface:#ffffff;--tag-bg:#e8e6e0;--ink:#1c1b19;--muted:#52504a;--border:#d6d3cb;--border-strong:#6e6b63;--accent:#2f5d50;--accent-ink:#ffffff;}",
        "html,body,.stApp{background-color:var(--bg)!important;color:var(--ink)!important;font-family:'Pretendard','SUIT','Apple SD Gothic Neo','Malgun Gothic',sans-serif!important;overflow-x:hidden;}",
        "header[data-testid='stHeader']{background-color:var(--bg)!important;}",
        "[data-testid='stSidebar']{background-color:var(--surface)!important;border-right:1px solid var(--border)!important;}",
        "h1,h2,h3,p,span,div{word-break:keep-all;}",
        "a[href],button:not(:disabled),[role='tab']:not([aria-disabled='true']){cursor:pointer!important;}",
        "*:focus-visible{outline:2px solid var(--accent)!important;outline-offset:2px!important;}",
        ".profile-card{text-align:center;padding:16px 0 8px 0;}",
        ".profile-mark{width:88px;height:88px;background-color:var(--accent);color:var(--accent-ink);border-radius:18px;margin:0 auto 14px auto;display:flex;align-items:center;justify-content:center;font-family:'D2Coding','Consolas','Menlo',monospace;font-size:32px;font-weight:700;letter-spacing:-0.02em;}",
        ".profile-title{font-size:22px;font-weight:700;color:var(--ink);margin:0 0 4px 0;}",
        ".profile-sub{font-size:14px;font-weight:600;color:var(--accent);margin:0;}",
        ".skill-wrap{display:flex;flex-wrap:wrap;gap:6px;margin-top:8px;}",
        ".skill-tag{display:inline-block;padding:5px 10px;background-color:var(--tag-bg);color:#2d2c28;border-radius:6px;font-size:12px;font-weight:600;font-family:'D2Coding','Consolas','Menlo',monospace;}",
        ".main-title{font-size:clamp(1.9rem,3.2vw,2.5rem);font-weight:700;letter-spacing:-0.025em;color:var(--ink);margin:0 0 10px 0;}",
        ".main-bio{font-size:1rem;line-height:1.7;color:var(--muted);max-width:60ch;margin:0 0 24px 0;}",
        ".info-card{background-color:var(--surface);padding:22px 24px;border-radius:12px;border:1px solid var(--border);margin-bottom:16px;}",
        ".info-card-title{font-size:1.05rem;font-weight:700;color:var(--ink);margin:0 0 8px 0;}",
        ".info-card-desc{font-size:0.94rem;line-height:1.6;color:var(--muted);margin:0;}",
        ".stack-card{background-color:var(--surface);padding:18px 20px;border-radius:12px;border:1px solid var(--border);margin-bottom:12px;}",
        ".stack-card-head{display:flex;align-items:center;justify-content:space-between;gap:8px;margin-bottom:6px;}",
        ".stack-card-name{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:1rem;font-weight:700;color:var(--ink);}",
        ".stack-card-cat{font-size:0.78rem;font-weight:600;color:var(--accent);background-color:var(--tag-bg);padding:2px 8px;border-radius:4px;}",
        ".stack-card-desc{font-size:0.9rem;line-height:1.55;color:var(--muted);margin:0;}",
        "button[data-baseweb='tab']{min-height:44px!important;color:var(--muted)!important;font-weight:600!important;}",
        "button[data-baseweb='tab'][aria-selected='true']{color:var(--accent)!important;}",
        "div[data-baseweb='tab-highlight']{background-color:var(--accent)!important;}",
        "@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:0.01ms!important;transition-duration:0.01ms!important;}}",
    ]
    st.markdown(f"<style>{''.join(rules)}</style>", unsafe_allow_html=True)


def render_skill_cards(items: list[tuple[str, str, str]]) -> None:
    for i in range(0, len(items), 2):
        cols = st.columns(2, gap="medium")
        for col, (name, cat, desc) in zip(cols, items[i : i + 2]):
            with col:
                card = (
                    "<div class='stack-card'>"
                    "<div class='stack-card-head'>"
                    f"<span class='stack-card-name'>{html.escape(name)}</span>"
                    f"<span class='stack-card-cat'>{html.escape(cat)}</span>"
                    "</div>"
                    f"<p class='stack-card-desc'>{html.escape(desc)}</p>"
                    "</div>"
                )
                st.markdown(card, unsafe_allow_html=True)


inject_css()

with st.sidebar:
    st.markdown(
        "<div class='profile-card'>"
        "<div class='profile-mark' aria-hidden='true'>M</div>"
        "<p class='profile-title'>About</p>"
        "<p class='profile-sub'>수학 전공</p>"
        "</div>",
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown("### Tech Skills")
    tags_html = "".join(f"<span class='skill-tag'>{html.escape(name)}</span>" for name, _, _ in SKILLS)
    st.markdown(f"<div class='skill-wrap'>{tags_html}</div>", unsafe_allow_html=True)

st.markdown("<h1 class='main-title'>About</h1>", unsafe_allow_html=True)
st.markdown(
    "<p class='main-bio'>수학을 전공하며 Python, JavaScript, TypeScript, Node.js, C++, Rust로 코드를 작성합니다.</p>",
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2, gap="medium")
with col1:
    st.markdown(
        "<div class='info-card'>"
        "<p class='info-card-title'>Mathematics</p>"
        "<p class='info-card-desc'>수리적 모델링과 논리적 구조화를 바탕으로 문제를 분석합니다.</p>"
        "</div>",
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        "<div class='info-card'>"
        "<p class='info-card-title'>Development</p>"
        "<p class='info-card-desc'>스크립트 작성부터 웹 애플리케이션, 시스템 프로그래밍까지 다룹니다.</p>"
        "</div>",
        unsafe_allow_html=True,
    )

st.divider()
st.subheader("Tech Stack")

tab_all, tab_web, tab_sys, tab_gen = st.tabs(["전체", "웹", "시스템", "범용"])

with tab_all:
    render_skill_cards(SKILLS)
with tab_web:
    render_skill_cards([s for s in SKILLS if s[1] == "웹"])
with tab_sys:
    render_skill_cards([s for s in SKILLS if s[1] == "시스템"])
with tab_gen:
    render_skill_cards([s for s in SKILLS if s[1] == "범용"])
