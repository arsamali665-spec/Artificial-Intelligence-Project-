from html import escape
import time
import plotly.graph_objects as go
import streamlit as st

st.set_page_config(page_title="CareerGuide AI", page_icon=":material/explore:", layout="wide")

# ---------- SAMPLE DATA (replace with backend results later) ----------
CAREERS = {
    "Data Scientist": dict(match=92, field="Technology", demand="High", about="Turns data into predictions and decisions.", skills=["Python", "Statistics", "SQL", "Machine learning"]),
    "Software Engineer": dict(match=87, field="Technology", demand="High", about="Designs and builds reliable applications.", skills=["Python", "Algorithms", "Git", "System design"]),
    "UX Designer": dict(match=78, field="Design", demand="Moderate", about="Shapes products around how people behave.", skills=["User research", "Prototyping", "Communication", "Visual design"]),
}
SKILLS = {"Python": (75, 90), "Statistics": (55, 85), "SQL": (40, 80), "Machine learning": (25, 75), "Communication": (70, 80)}  # (current, target)
ROADMAP = {
    "Short term: 0 to 6 months": [("Strengthen Python", "Finish two small data projects.", True), ("Learn SQL", "Practise joins and aggregations.", False)],
    "Medium term: 6 to 18 months": [("Study machine learning", "Build and evaluate three models.", False), ("Complete an internship", "Work on real data with a team.", False)],
    "Long term: 18 months onwards": [("Publish a portfolio", "Present your best work with clear results.", False), ("Apply for data scientist roles", "Target junior positions first.", False)],
}
STEPS = [  # title, [(key, question, options, multiple)]
    ("Education", [("level", "What is your current education level?", ["Intermediate", "Bachelor's", "Master's", "Other"], False),
                   ("background", "What is your background?", ["Pre-Engineering", "Pre-Medical", "Computer Science", "Commerce", "Arts"], False)]),
    ("Technical skills", [("skills", "Which skills do you have?", ["Python", "Mathematics", "SQL", "Design", "Writing", "Lab work"], True)]),
    ("Interests", [("interests", "What interests you?", ["Technology", "Science", "Medicine", "Business", "Art and Design", "Education", "Law", "Finance", "Engineering", "Media", "Social Sciences"], True)]),
    ("Work style", [("work", "Which work interests you most?", ["Problem solving", "Helping people", "Creative work", "Business activities", "Research"], False),
                    ("strength", "What is your strongest area?", ["Mathematics", "Communication", "Creativity", "Analytical thinking", "Practical skills"], False),
                    ("place", "Which environment do you prefer?", ["Office", "Hospital or lab", "Remote", "Outdoors", "Flexible"], False)]),
    ("Career goals", [("goal", "What is your main priority?", ["High income", "Job stability", "Personal interest", "Helping society", "Work-life balance"], False)]),
]

# ---------- STYLE (follows the active Streamlit theme) ----------
dark = st.context.theme.type == "dark"
tokens = ("--bg:#0B0B14;--glass:rgba(255,255,255,.06);--edge:rgba(255,255,255,.14);--muted:#AAA9BD;--solid:#1B1A2A" if dark else
          "--bg:#F3F3FA;--glass:rgba(255,255,255,.55);--edge:rgba(255,255,255,.9);--muted:#5F5E72;--solid:#FFFFFF")
st.markdown(f"<style>:root{{{tokens}}}</style>", unsafe_allow_html=True)
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700;800&display=swap');
html, body, .stApp, h1, h2, h3, p, label, button, input, textarea {font-family:'Manrope',sans-serif}
.stApp {background:radial-gradient(at 10% 0%,#7c5cff38,transparent 45%),radial-gradient(at 95% 25%,#22c3ee2e,transparent 40%),radial-gradient(at 60% 100%,#ff5caa26,transparent 45%),var(--bg);background-attachment:fixed}
header[data-testid="stHeader"] {background:transparent}
.block-container {max-width:1100px;padding-top:3.5rem}
h1,h2,h3 {letter-spacing:-.025em}
.card, [data-testid="stSidebar"], [data-testid="stForm"], [data-testid="stExpander"] {background:var(--glass)!important;backdrop-filter:blur(24px) saturate(180%);-webkit-backdrop-filter:blur(24px) saturate(180%);border:1px solid var(--edge)!important}
.card {border-radius:26px;padding:22px;box-shadow:inset 0 1px 0 var(--edge),0 10px 30px #1a10501a;animation:pop .7s cubic-bezier(.22,1.4,.36,1) backwards;transition:translate .45s cubic-bezier(.22,1.6,.36,1),scale .45s cubic-bezier(.22,1.6,.36,1)}
.card:nth-child(2) {animation-delay:.07s}.card:nth-child(3) {animation-delay:.14s}.card:nth-child(4) {animation-delay:.21s}
.card:hover {translate:0 -5px;scale:1.015}.card:active {scale:.97}
.grid {display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:16px;margin:12px 0 24px}
.card h3 {font-size:1.05rem;margin:0;padding:0}.card p {color:var(--muted);margin:6px 0}
.big {font-size:2rem;font-weight:800}
.tag {display:inline-block;background:var(--glass);border:1px solid var(--edge);border-radius:99px;padding:3px 11px;margin:4px 4px 0 0;font-size:.8rem}
.ring {width:68px;height:68px;border-radius:50%;display:grid;place-items:center;margin-bottom:14px;background:conic-gradient(#7c5cff calc(var(--v)*1%),#8884 0)}
.ring b {width:54px;height:54px;border-radius:50%;background:var(--solid);display:grid;place-items:center}
.hero {padding:48px 0 28px;animation:pop .8s cubic-bezier(.22,1.4,.36,1)}
.hero h1 {font-size:clamp(2.4rem,6vw,4.2rem);line-height:1.05;max-width:14ch}
.hero p {font-size:1.1rem;color:var(--muted);max-width:52ch}
.line {border-left:2px solid #7c5cff66;margin:8px 0 24px 8px;padding-left:24px}
.line .card {position:relative;margin-bottom:12px}
.line .done {border-left:4px solid #7c5cff!important}
.stButton button, .stFormSubmitButton button, [data-testid^="stBaseButton-pills"] {border-radius:99px;transition:transform .4s cubic-bezier(.22,1.6,.36,1),box-shadow .3s}
.stApp button:hover {transform:scale(1.03);box-shadow:0 0 22px #7c5cff55}.stApp button:active {transform:scale(.94)}
[data-testid^="stBaseButton-pills"] {min-height:48px;padding:8px 20px}
.intro {text-align:center;padding:6vh 0 24px;animation:pop 1s cubic-bezier(.22,1.4,.36,1)}
.orb {position:relative;width:210px;height:210px;margin:0 auto 40px;animation:breathe 3.2s ease-in-out infinite}
.orb i {position:absolute;inset:0;background:conic-gradient(#22d3ee,#6366f1,#d946ef,#fb7185,#22d3ee);animation:spin 6s linear infinite,morph 5s ease-in-out infinite}
.orb i:first-child {filter:blur(34px);opacity:.8}
.orb i:nth-child(2) {inset:14px;filter:blur(6px);animation-duration:4s,3.5s;animation-direction:reverse}
.orb i:nth-child(3) {inset:52px;background:radial-gradient(#fff,#ffffff55 50%,transparent 72%);filter:blur(8px)}
@keyframes spin {to {rotate:360deg}}
@keyframes morph {0%,100% {border-radius:50%} 33% {border-radius:42% 58% 55% 45%} 66% {border-radius:57% 43% 44% 56%}}
@keyframes breathe {50% {scale:1.08}}
@keyframes pop {from {opacity:0;translate:0 24px;scale:.94}}
@media (prefers-reduced-motion:reduce) {* {animation:none!important;transition:none!important}}
</style>""", unsafe_allow_html=True)

ss = st.session_state
ss.setdefault("page", "Welcome")
ss.setdefault("step", 0)
ss.setdefault("answers", {})
ss.setdefault("profile", {})
ss.setdefault("assessment", None)

# ---------- COMPONENTS ----------
def goto(page): ss.page = page
def move(n): ss.step += n
def html(s): st.markdown(s, unsafe_allow_html=True)
def grid(cards): html('<div class="grid">' + "".join(f'<div class="card">{c}</div>' for c in cards) + "</div>")
def tags(items): return "".join(f'<span class="tag">{escape(i)}</span>' for i in items)
def button(label, page, **kw): st.button(label, on_click=goto, args=(page,), width="stretch", **kw)
def header(title, sub):
    st.title(title); st.caption(sub)

def career_cards():
    grid([f'<div class="ring" style="--v:{c["match"]}"><b>{c["match"]}%</b></div><h3>{n}</h3><p>{c["about"]}</p><p>{c["field"]}, {c["demand"].lower()} demand</p>{tags(c["skills"])}' for n, c in CAREERS.items()])

def skill_bars():
    for name, (now, target) in SKILLS.items():
        st.progress(now, text=f"{name}: {now}% of a {target}% target")

# ---------- PAGES ----------
def welcome():
    html('<div class="hero"><h1>Discover your career potential.</h1><p>Answer a few questions, see which careers suit you, and get a clear plan for the skills to learn next.</p></div>')
    left, _ = st.columns([1, 3])
    with left: button("Get started", "Career Assessment", type="primary")
    grid(["<h3>Guided assessment</h3><p>Five short steps about your studies, skills and goals.</p>",
          "<h3>Career matches</h3><p>Compare options by fit, skills and demand.</p>",
          "<h3>Learning roadmap</h3><p>See what to do now, next and later.</p>"])

def dashboard():
    first = (ss.profile.get("name") or "").split()
    header(f"Welcome back, {first[0]}" if first else "Welcome back", "Figures below are sample data.")
    status = "Complete" if ss.assessment else f"Step {ss.step + 1} of {len(STEPS)}"
    grid([f'<p>{label}</p><div class="big">{value}</div>' for label, value in [("Assessment", status), ("Best match", "92%"), ("Skills tracked", len(SKILLS)), ("Milestones done", "1 of 6")]])
    a, b, c = st.columns(3)
    with a: button("Continue assessment", "Career Assessment", type="primary")
    with b: button("Analyse skills", "Skills Analysis")
    with c: button("Open roadmap", "Career Roadmap")
    st.subheader("Recommended careers"); career_cards()
    a, b = st.columns(2)
    with a:
        st.subheader("Skills overview"); skill_bars()
    with b:
        st.subheader("Recent activity")
        grid(["<p>Completed the milestone “Strengthen Python”</p><p>Saved Data Scientist to your shortlist</p><p>Added SQL to your skills</p>"])

def assessment():
    header("Career assessment", "Choose the options that describe you best.")
    title, questions = STEPS[ss.step]
    st.progress((ss.step + 1) / len(STEPS), text=f"Step {ss.step + 1} of {len(STEPS)}: {title}")
    for key, question, options, multi in questions:
        if key not in ss: ss[key] = ss.answers.get(key, [] if multi else None)
        ss.answers[key] = st.pills(question, options, selection_mode="multi" if multi else "single", key=key)
    ready = all(ss.answers[q[0]] for q in questions)
    a, _, b = st.columns([1, 2, 1])
    with a: st.button("Previous", on_click=move, args=(-1,), disabled=ss.step == 0, width="stretch")
    with b:
        if ss.step < len(STEPS) - 1:
            st.button("Continue", on_click=move, args=(1,), disabled=not ready, type="primary", width="stretch")
        elif st.button("See my matches", disabled=not ready, type="primary", width="stretch"):
            with st.spinner("Preparing your matches..."): time.sleep(1)
            ss.assessment = dict(ss.answers)
            st.success("Assessment saved. Open Career Recommendations to see sample matches.")

def recommendations():
    header("Career recommendations", "Sample matches. They do not yet use your answers.")
    career_cards()
    st.subheader("Compare careers")
    names = list(CAREERS)
    for i, (col, label) in enumerate(zip(st.columns(2), ["First career", "Second career"])):
        with col:
            n = st.selectbox(label, names, index=i)
            c = CAREERS[n]
            grid([f'<h3>{n}</h3><div class="big">{c["match"]}%</div><p>{c["field"]}, {c["demand"].lower()} demand</p>{tags(c["skills"])}'])

def skills():
    header("Skills analysis", "Your sample skills against a data scientist target.")
    names = list(SKILLS)
    fig = go.Figure()
    for i, (label, color) in enumerate([("Current", "#5B4BDB"), ("Target", "#A5A3B5")]):
        vals = [SKILLS[n][i] for n in names]
        fig.add_bar(y=names, x=vals, name=label, orientation="h", marker_color=color)
    fig.update_layout(barmode="group", height=380, margin=dict(l=0, r=0, t=10, b=0), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", yaxis_autorange="reversed", legend_orientation="h", xaxis_range=[0, 100])
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
    skill_bars()
    st.subheader("Where to focus")
    for name, (now, target) in sorted(SKILLS.items(), key=lambda s: s[1][0] - s[1][1])[:3]:
        with st.expander(f"{name}: {target - now} points to close"):
            st.write(f"Take a beginner-to-intermediate {name} course, then use it in one small project.")

def roadmap():
    header("Career roadmap", "Sample path towards data scientist.")
    for period, items in ROADMAP.items():
        st.subheader(period)
        html('<div class="line">' + "".join(f'<div class="card {"done" if d else ""}"><h3>{t}</h3><p>{x}</p><span class="tag">{"Done" if d else "To do"}</span></div>' for t, x, d in items) + "</div>")

def profile():
    header("Your profile", "Saved for this session only.")
    p = ss.profile
    info, settings = st.tabs(["Details", "Settings"])
    with info:
        with st.form("profile_form"):
            levels = STEPS[0][1][0][2]
            name = st.text_input("Full name", p.get("name", ""))
            education = st.selectbox("Education level", levels, index=levels.index(p.get("education", levels[0])))
            subjects = st.text_input("Subjects or background", p.get("subjects", ""))
            interests = st.multiselect("Interests", STEPS[2][1][0][2], p.get("interests", []))
            skill_text = st.text_area("Current skills", p.get("skills", ""))
            if st.form_submit_button("Save profile", type="primary"):
                ss.profile = dict(name=name, education=education, subjects=subjects, interests=interests, skills=skill_text)
                st.success("Profile saved.")
    with settings:
        for key, label in [("mail", "Email me roadmap reminders"), ("share", "Include my profile in recommendations")]:
            ss[key] = st.toggle(label, value=ss.get(key, False))
        st.caption("These switches are visual only for now.")

# ---------- INTRO SCREEN ----------
def enter(): ss.intro_done = True
if not ss.get("intro_done"):
    st.markdown('<div class="intro"><div class="orb"><i></i><i></i><i></i></div><h1>CareerGuide AI</h1><p>Your next step starts here.</p></div>', unsafe_allow_html=True)
    _, mid, _ = st.columns([2, 1, 2])
    mid.button("Begin", on_click=enter, type="primary", width="stretch")
    st.stop()

# ---------- NAVIGATION ----------
PAGES = {"Welcome": (welcome, "home"), "Dashboard": (dashboard, "dashboard"), "Career Assessment": (assessment, "checklist"),
         "Career Recommendations": (recommendations, "work"), "Skills Analysis": (skills, "bar_chart"),
         "Career Roadmap": (roadmap, "route"), "User Profile": (profile, "person")}
st.markdown("""<style>
.brand,.user {display:flex;align-items:center;gap:12px}
.brand {margin-bottom:8px}.brand b {font-size:1.15rem;display:block}.brand small,.user small {color:var(--muted);display:block}
.logo,.avatar {width:44px;height:44px;flex:none;display:grid;place-items:center;border-radius:14px;color:#fff;font-weight:800;background:linear-gradient(135deg,#22d3ee,#6366f1 50%,#d946ef);box-shadow:0 6px 20px #7c5cff66}
.group {color:var(--muted);font-size:.8rem;font-weight:700;margin:14px 0 2px 12px}
[class*="st-key-nav_"] button {justify-content:flex-start;min-height:44px;padding:8px 14px;border-radius:14px;border:1px solid transparent}
[class*="st-key-nav_"] button > div {justify-content:flex-start;width:100%}
[class*="st-key-nav_"] button[kind="tertiary"]:hover {background:var(--glass);border-color:var(--edge);transform:translateX(4px)}
[class*="st-key-nav_"] button[kind="primary"] {background:linear-gradient(100deg,#6366f1,#8b5cf6 60%,#c04ae8);color:#fff;box-shadow:inset 0 1px 0 #ffffff55,0 8px 22px #7c5cff55}
.user {margin-top:24px;padding:14px;border-radius:20px;background:var(--glass);border:1px solid var(--edge)}
.avatar {border-radius:50%;width:40px;height:40px}
</style>""", unsafe_allow_html=True)

GROUPS = {"Overview": ["Welcome", "Dashboard"], "Your career": ["Career Assessment", "Career Recommendations", "Skills Analysis", "Career Roadmap"], "Account": ["User Profile"]}
with st.sidebar:
    html('<div class="brand"><div class="logo">CG</div><div><b>CareerGuide AI</b><small>Career planning assistant</small></div></div>')
    for group, pages in GROUPS.items():
        html(f'<div class="group">{group}</div>')
        for n in pages:
            st.button(n, key="nav_" + n.replace(" ", "_"), icon=f":material/{PAGES[n][1]}:", on_click=goto, args=(n,),
                      type="primary" if ss.page == n else "tertiary", width="stretch")
    name = ss.profile.get("name") or "Guest student"
    html(f'<div class="user"><div class="avatar">{escape(name[0].upper())}</div><div><b>{escape(name)}</b><small>{"Assessment complete" if ss.assessment else "Assessment not finished"}</small></div></div>')
PAGES[ss.page][0]()