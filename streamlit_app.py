import html
import streamlit as st

st.set_page_config(
    page_title="Mathematics",
    page_icon="∎",
    layout="wide",
    initial_sidebar_state="expanded",
)

STACK = [
    ("Lean 4", "Proof", "Theorem proving and formal verification"),
    ("Rust", "Systems", "Memory-safe systems and CLI tooling"),
    ("C++", "Systems", "Low-level performance and algorithms"),
    ("Python", "Scripting", "Numerical computation and automation"),
    ("TypeScript", "Web", "Statically typed web applications"),
    ("JavaScript", "Web", "Browser scripting and UI logic"),
    ("Node.js", "Web", "JavaScript runtime and server tooling"),
]


def inject_css() -> None:
    # Single-line CSS prevents CommonMark from interpreting indented lines as code blocks.
    rules = [
        ":root{--bg:#f1f0ec;--surface:#ffffff;--stone:#e6e4de;--ink:#1c1b19;--muted:#52504a;--border:#d4d1c9;--border-strong:#6e6b63;--accent:#2f5d50;--accent-ink:#ffffff;}",
        "html,body,.stApp{background-color:var(--bg)!important;color:var(--ink)!important;font-family:'Pretendard','Inter',-apple-system,BlinkMacSystemFont,sans-serif!important;overflow-x:hidden;}",
        "header[data-testid='stHeader']{background-color:var(--bg)!important;}",
        "[data-testid='stSidebar']{background-color:var(--surface)!important;border-right:1px solid var(--border)!important;}",
        ".block-container{max-width:980px!important;padding-top:2.5rem!important;padding-bottom:4rem!important;}",
        "a[href],button:not(:disabled),[role='tab']:not([aria-disabled='true']){cursor:pointer!important;}",
        "*:focus-visible{outline:2px solid var(--accent)!important;outline-offset:2px!important;}",
        ".sb-head{padding:12px 0 6px 0;}",
        ".sb-mark{display:inline-flex;align-items:center;justify-content:center;width:44px;height:44px;border:1.5px solid var(--ink);border-radius:8px;margin-bottom:14px;background-color:var(--bg);}",
        ".sb-title{font-size:1.15rem;font-weight:700;letter-spacing:-0.02em;color:var(--ink);margin:0 0 2px 0;}",
        ".sb-sub{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.8rem;color:var(--accent);margin:0;}",
        ".sb-label{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.75rem;letter-spacing:0.06em;text-transform:uppercase;color:var(--muted);margin:0 0 10px 0;}",
        ".chip-wrap{display:flex;flex-wrap:wrap;gap:6px;}",
        ".chip{display:inline-block;padding:4px 9px;background-color:var(--stone);color:var(--ink);border-radius:5px;font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.78rem;font-weight:600;}",
        ".chip-accent{background-color:var(--accent);color:var(--accent-ink);}",
        ".hero-h1{font-size:clamp(2.1rem,4vw,3.1rem);font-weight:700;letter-spacing:-0.035em;line-height:1.12;color:var(--ink);margin:0 0 10px 0;}",
        ".hero-sub{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.92rem;color:var(--muted);margin:0 0 36px 0;}",
        ".pillar{border-top:2px solid var(--ink);padding-top:14px;margin-bottom:24px;}",
        ".pillar-num{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.76rem;color:var(--accent);font-weight:600;margin:0 0 6px 0;}",
        ".pillar-title{font-size:1.05rem;font-weight:700;color:var(--ink);margin:0 0 6px 0;}",
        ".pillar-stack{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.84rem;color:var(--muted);margin:0;}",
        ".section-label{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.78rem;letter-spacing:0.06em;text-transform:uppercase;color:var(--muted);margin:28px 0 8px 0;}",
        ".stack-sheet{background-color:var(--surface);border:1px solid var(--border);border-radius:8px;overflow:hidden;margin-top:8px;}",
        ".stack-row{display:grid;grid-template-columns:130px 100px 1fr;gap:12px;align-items:baseline;padding:13px 18px;border-bottom:1px solid var(--border);}",
        ".stack-row:last-child{border-bottom:none;}",
        ".st-name{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.94rem;font-weight:700;color:var(--ink);}",
        ".st-cat{font-family:'D2Coding','Consolas','Menlo',monospace;font-size:0.78rem;font-weight:600;color:var(--accent);}",
        ".st-desc{font-size:0.92rem;color:var(--muted);line-height:1.5;}",
        "button[data-baseweb='tab']{min-height:44px!important;color:var(--muted)!important;font-weight:600!important;}",
        "button[data-baseweb='tab'][aria-selected='true']{color:var(--ink)!important;}",
        "div[data-baseweb='tab-highlight']{background-color:var(--accent)!important;}",
        "@media (max-width:680px){.stack-row{grid-template-columns:1fr;gap:4px;padding:12px 14px;}}",
        "@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:0.01ms!important;transition-duration:0.01ms!important;}}",
    ]
    st.markdown(f"<style>{''.join(rules)}</style>", unsafe_allow_html=True)


def render_sheet(rows: list[tuple[str, str, str]]) -> None:
    items_html = "".join(
        "<div class='stack-row'>"
        f"<span class='st-name'>{html.escape(name)}</span>"
        f"<span class='st-cat'>{html.escape(cat)}</span>"
        f"<span class='st-desc'>{html.escape(desc)}</span>"
        "</div>"
        for name, cat, desc in rows
    )
    st.markdown(f"<div class='stack-sheet'>{items_html}</div>", unsafe_allow_html=True)


inject_css()

with st.sidebar:
    st.markdown(
        "<div class='sb-head'>"
        "<div class='sb-mark' aria-hidden='true'>"
        "<svg width='18' height='18' viewBox='0 0 18 18'>"
        "<rect x='2' y='2' width='14' height='14' fill='none' stroke='#1c1b19' stroke-width='1.5'/>"
        "<rect x='7' y='7' width='4' height='4' fill='#2f5d50'/>"
        "</svg>"
        "</div>"
        "<p class='sb-title'>Mathematics</p>"
        "<p class='sb-sub'>Formal Proof &amp; Code</p>"
        "</div>",
        unsafe_allow_html=True,
    )
    st.divider()
    st.markdown("<p class='sb-label'>Tech Skills</p>", unsafe_allow_html=True)
    chips = "".join(
        f"<span class='chip{' chip-accent' if name == 'Lean 4' else ''}'>{html.escape(name)}</span>"
        for name, _, _ in STACK
    )
    st.markdown(f"<div class='chip-wrap'>{chips}</div>", unsafe_allow_html=True)

st.markdown("<h1 class='hero-h1'>Mathematics</h1>", unsafe_allow_html=True)
st.markdown("<p class='hero-sub'>Proof Assistants · Systems · Web</p>", unsafe_allow_html=True)

c1, c2, c3 = st.columns(3, gap="medium")
with c1:
    st.markdown(
        "<div class='pillar'>"
        "<p class='pillar-num'>01</p>"
        "<p class='pillar-title'>Formal Proof</p>"
        "<p class='pillar-stack'>Lean 4</p>"
        "</div>",
        unsafe_allow_html=True,
    )
with c2:
    st.markdown(
        "<div class='pillar'>"
        "<p class='pillar-num'>02</p>"
        "<p class='pillar-title'>Systems</p>"
        "<p class='pillar-stack'>Rust · C++</p>"
        "</div>",
        unsafe_allow_html=True,
    )
with c3:
    st.markdown(
        "<div class='pillar'>"
        "<p class='pillar-num'>03</p>"
        "<p class='pillar-title'>Scripting &amp; Web</p>"
        "<p class='pillar-stack'>Python · TS · JS · Node.js</p>"
        "</div>",
        unsafe_allow_html=True,
    )

st.markdown("<p class='section-label'>Stack Index</p>", unsafe_allow_html=True)

t_all, t_proof, t_sys, t_web = st.tabs(["All (7)", "Proof (1)", "Systems (2)", "Web & Scripting (4)"])

with t_all:
    render_sheet(STACK)
with t_proof:
    render_sheet([s for s in STACK if s[1] == "Proof"])
with t_sys:
    render_sheet([s for s in STACK if s[1] == "Systems"])
with t_web:
    render_sheet([s for s in STACK if s[1] in ("Web", "Scripting")])
