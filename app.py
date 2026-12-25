from html import escape

import plotly.graph_objects as go
import streamlit as st

from ai_engine.knowledge_base import (
    load_careers,
    load_learning_resources,
    load_qualification_pathways,
    load_skills,
    load_subjects,
    validate_knowledge_base,
)
from ai_engine.recommendation_engine import recommend_careers
from ai_engine.constraints import solve_career_csp
from ai_engine.career_rules import evaluate_career_rules
from ai_engine.pathway_search import plan_career_pathway


st.set_page_config(page_title="CareerGuide AI", page_icon=":material/explore:", layout="wide")


# ---------- LOAD THE PROJECT KNOWLEDGE BASE ----------
@st.cache_data
def get_project_data():
    return {
        "careers": load_careers(),
        "skills": load_skills(),
        "subjects": load_subjects(),
        "pathways": load_qualification_pathways(),
        "resources": load_learning_resources(),
        "validation": validate_knowledge_base(),
    }


try:
    DATA = get_project_data()
    CAREERS = DATA["careers"]
    SKILL_RECORDS = DATA["skills"]
    SUBJECT_RECORDS = DATA["subjects"]
    QUALIFICATION_PATHWAYS = DATA["pathways"]
    LEARNING_RESOURCES = DATA["resources"]
except Exception as error:
    st.error(f"The project data could not be loaded: {error}")
    st.info("Check that the six JSON files are present inside the project's data folder.")
    st.stop()

CAREER_BY_ID = {career["id"]: career for career in CAREERS}
SKILL_BY_ID = {skill["id"]: skill for skill in SKILL_RECORDS}
SKILL_NAME_TO_ID = {skill["name"]: skill["id"] for skill in SKILL_RECORDS}
SKILL_ID_TO_NAME = {skill["id"]: skill["name"] for skill in SKILL_RECORDS}
SUBJECT_OPTIONS = sorted(subject["name"] for subject in SUBJECT_RECORDS)
SKILL_OPTIONS = sorted(skill["name"] for skill in SKILL_RECORDS)
INTEREST_OPTIONS = sorted({interest for career in CAREERS for interest in career.get("interests", [])})
FIELD_OPTIONS = sorted({career.get("field", "Other") for career in CAREERS})


# ---------- ASSESSMENT QUESTIONS ----------
STEPS = [
    ("Education", [
        ("level", "What is your current education level?", ["Intermediate", "University"], False),
        ("country", "Where do you plan to study or work?", ["Pakistan", "International"], False),
        ("subjects", "Which subjects have you studied?", SUBJECT_OPTIONS, True),
    ]),
    ("Current skills", [
        ("skills", "Which skills do you currently have?", SKILL_OPTIONS, True),
    ]),
    ("Interests", [
        ("interests", "Which topics or activities interest you?", INTEREST_OPTIONS, True),
    ]),
]


# ---------- STYLE (PRESERVED FROM THE ORIGINAL FRONTEND) ----------
dark = st.context.theme.type == "dark"
tokens = (
    "--bg:#0B0B14;--glass:rgba(255,255,255,.06);--edge:rgba(255,255,255,.14);--muted:#AAA9BD;--solid:#1B1A2A"
    if dark else
    "--bg:#F3F3FA;--glass:rgba(255,255,255,.55);--edge:rgba(255,255,255,.9);--muted:#5F5E72;--solid:#FFFFFF"
)
st.markdown(f"<style>:root{{{tokens}}}</style>", unsafe_allow_html=True)
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;700;800&display=swap');
html, body, .stApp, h1, h2, h3, p, label, button, input, textarea {font-family:'Manrope',sans-serif}
.stApp {
    background:
        radial-gradient(ellipse at 8% 8%,#7c5cff42,transparent 38%),
        radial-gradient(ellipse at 92% 18%,#22c3ee35,transparent 34%),
        radial-gradient(ellipse at 78% 88%,#ff5caa2b,transparent 38%),
        radial-gradient(ellipse at 38% 58%,#8b5cf615,transparent 42%),
        var(--bg);
    background-attachment:fixed;
    overflow-x:hidden;
}
/* Soft ambient shapes add depth without competing with page content. */
.stApp::before {
    content:"";
    position:fixed;
    z-index:0;
    pointer-events:none;
    width: min(48vw, 620px);
    height: min(48vw, 620px);
    top: 12%;
    right: -13%;
    border-radius: 42% 58% 63% 37% / 43% 42% 58% 57%;
    background:linear-gradient(135deg,#7c5cff22,#22c3ee18 48%,#ec489918);
    border:1px solid #ffffff0c;
    filter:blur(2px);
    animation:ambientFloat 18s ease-in-out infinite alternate;
}
.stApp::after {
    content:"";
    position:fixed;
    z-index:0;
    pointer-events:none;
    inset:0;
    opacity:.20;
    background-image:radial-gradient(#b9b4ff 1px,transparent 1.4px);
    background-size:25px 25px;
    mask-image:linear-gradient(115deg,transparent 8%,#000 48%,transparent 88%);
    -webkit-mask-image:linear-gradient(115deg,transparent 8%,#000 48%,transparent 88%);
}
.stApp [data-testid="stAppViewContainer"], .stApp [data-testid="stSidebar"], header[data-testid="stHeader"] {position:relative;z-index:1}
header[data-testid="stHeader"] {background:transparent}
.block-container {max-width:1100px;padding-top:3.5rem;position:relative;z-index:1}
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
@keyframes ambientFloat {from {transform:translate3d(0,-2%,0) rotate(-8deg)} to {transform:translate3d(-8%,7%,0) rotate(10deg)}}
@media (prefers-reduced-motion:reduce) {* {animation:none!important;transition:none!important}}
/* Sidebar: compact product-style navigation */
[data-testid="stSidebar"] > div:first-child {padding-top:1.35rem}
[data-testid="stSidebar"] [data-testid="stVerticalBlock"] {gap:.45rem}
.brand {display:flex;align-items:center;gap:12px;padding:10px 9px 19px;margin-bottom:12px;border-bottom:1px solid var(--edge)}
.brand b {font-size:1.08rem;letter-spacing:-.035em;display:block}
.brand small,.user small {color:var(--muted);display:block;font-size:.76rem;margin-top:2px}
.logo,.avatar {width:46px;height:46px;flex:none;display:grid;place-items:center;border-radius:15px;color:#fff;font-weight:800;background:linear-gradient(135deg,#22c3ee,#6366f1 50%,#d946ef);box-shadow:0 7px 22px #7c5cff66}
.group {color:var(--muted);font-size:.69rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin:17px 0 5px 10px;opacity:.82}
[data-testid="stSidebar"] [class*="st-key-nav_"] {margin:1px 0}
[data-testid="stSidebar"] [class*="st-key-nav_"] button {display:flex;justify-content:flex-start;align-items:center;min-height:45px;padding:8px 13px;border-radius:13px;border:1px solid transparent;background:transparent;transition:background .22s ease,border-color .22s ease,transform .22s ease,box-shadow .22s ease}
[data-testid="stSidebar"] [class*="st-key-nav_"] button > div {justify-content:flex-start;width:100%;gap:11px}
[data-testid="stSidebar"] [class*="st-key-nav_"] button p {font-size:.88rem;font-weight:550}
[data-testid="stSidebar"] [class*="st-key-nav_"] button[kind="tertiary"] {color:var(--muted)}
[data-testid="stSidebar"] [class*="st-key-nav_"] button[kind="tertiary"]:hover {background:var(--glass);border-color:var(--edge);color:inherit;transform:translateX(3px)}
[data-testid="stSidebar"] [class*="st-key-nav_"] button[kind="primary"] {background:linear-gradient(105deg,#6256dc 0%,#8558e8 62%,#b64cdb 100%);color:#fff;border-color:#ffffff22;box-shadow:inset 0 1px 0 #ffffff44,0 7px 20px #7654df42}
[data-testid="stSidebar"] [class*="st-key-nav_"] button[kind="primary"] p {color:#fff;font-weight:700}
[data-testid="stSidebar"] [class*="st-key-nav_"] button[kind="primary"]:before {content:"";width:3px;height:19px;border-radius:9px;background:#fff;position:absolute;left:0;opacity:.9}
.user {display:flex;align-items:center;gap:11px;margin-top:23px;padding:13px;border-radius:17px;background:linear-gradient(135deg,var(--glass),rgba(124,92,255,.10));border:1px solid var(--edge);box-shadow:inset 0 1px 0 #ffffff12}
.user b {font-size:.86rem;display:block;max-width:175px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.avatar {border-radius:13px;width:39px;height:39px;font-size:.95rem}
@media (max-width: 700px) {
  [data-testid="stSidebar"] [class*="st-key-nav_"] button {min-height:43px}
}
</style>""", unsafe_allow_html=True)


# ---------- SESSION STATE ----------
ss = st.session_state
ss.setdefault("page", "Welcome")
ss.setdefault("step", 0)
ss.setdefault("answers", {})
ss.setdefault("profile", {})
ss.setdefault("assessment", None)
ss.setdefault("intro_done", False)


# ---------- GENERAL HELPERS ----------
def goto(page):
    ss.page = page


def move(amount):
    ss.step = max(0, min(ss.step + amount, len(STEPS) - 1))


def html(content):
    st.markdown(content, unsafe_allow_html=True)


def grid(cards):
    html('<div class="grid">' + "".join(f'<div class="card">{card}</div>' for card in cards) + "</div>")


def tags(items):
    return "".join(f'<span class="tag">{escape(str(item))}</span>' for item in items)


def button(label, page, **kwargs):
    st.button(label, on_click=goto, args=(page,), width="stretch", **kwargs)


def header(title, subtitle):
    st.title(title)
    st.caption(subtitle)


def current_profile():
    """Convert the assessment answers into the field names used by the AI modules."""
    answers = ss.assessment or {}
    selected_skill_names = answers.get("skills", [])
    return {
        "education_level": answers.get("level", ""),
        "country_scope": answers.get("country", "Pakistan"),
        "subjects": answers.get("subjects", []),
        "skills": [SKILL_NAME_TO_ID[name] for name in selected_skill_names if name in SKILL_NAME_TO_ID],
        "interests": answers.get("interests", []),
        # The current career dataset has no populated work_styles values.
        "work_styles": [],
    }


def get_ranked_careers(profile=None):
    profile = profile or current_profile()
    return recommend_careers(profile, top_n=len(CAREERS))


def get_shortlist(profile=None, constraints=None, size=5):
    ranked = get_ranked_careers(profile)
    return solve_career_csp(ranked, constraints=constraints or {}, shortlist_size=size)


def career_evidence(item, profile=None):
    """Build transparent evidence from the profile and the career knowledge base."""
    profile = profile or current_profile()
    career = get_career_record(item)
    matched_skill_ids = item.get("matched_skills", [])
    matched_skills = [SKILL_ID_TO_NAME.get(skill, skill) for skill in matched_skill_ids]
    matched_subjects = item.get("matched_subjects", [])
    career_interests = set(career.get("interests", []))
    matched_interests = sorted(career_interests.intersection(profile.get("interests", [])))
    return matched_skills, matched_subjects, matched_interests


def career_cards(results, profile=None):
    if not results:
        st.info("Complete the career assessment to generate recommendations from your answers.")
        return
    cards = []
    for item in results:
        score = max(0, min(100, round(item.get("match_score", 0))))
        matched_skills, matched_subjects, matched_interests = career_evidence(item, profile)
        evidence_count = len(matched_skills) + len(matched_subjects) + len(matched_interests)
        evidence_label = f"{evidence_count} profile matches identified" if evidence_count else "Limited direct matches recorded"
        cards.append(
            f'<div class="ring" style="--v:{score}"><b>{score}%</b></div>'
            f'<h3>{escape(item.get("career_name", "Career"))}</h3>'
            f'<p>{escape(item.get("description", ""))}</p>'
            f'<p>{escape(item.get("field", ""))}</p>'
            f'<span class="tag">{escape(evidence_label)}</span>'
            f'{tags(matched_skills[:3])}'
        )
    grid(cards)


def get_career_record(recommendation):
    return CAREER_BY_ID.get(recommendation.get("career_id"), {})


def show_rule_evaluation(recommendation, profile):
    career = get_career_record(recommendation)
    if not career:
        st.warning("The career record could not be found in the knowledge base.")
        return
    result = evaluate_career_rules(career, profile)
    st.markdown(f"**Rule-based result:** {result['overall_rule_result'].replace('_', ' ').title()}")
    st.write(result["summary"])
    for rule in result["rules"]:
        icon = "✓" if rule["result"] in ("matched", "pathway_listed", "not_flagged") else "!"
        st.write(f"{icon} **{rule['result'].replace('_', ' ').title()}:** {rule['explanation']}")
    if result["regulated_profession"]:
        st.warning("This is a regulated profession. Verify country-specific accreditation and licensing with the relevant authority.")
    with st.expander("Rule evaluation limitations"):
        for limitation in result["limitations"]:
            st.write(f"- {limitation}")


def show_match_evidence(recommendation, profile):
    """Show the profile evidence behind a recommendation without inventing scores."""
    matched_skills, matched_subjects, matched_interests = career_evidence(recommendation, profile)
    career = get_career_record(recommendation)
    st.markdown("#### Evidence from your assessment")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Matched skills", len(matched_skills))
        st.write(", ".join(matched_skills) if matched_skills else "No direct skill matches recorded")
    with col2:
        st.metric("Matched subjects", len(matched_subjects))
        st.write(", ".join(matched_subjects) if matched_subjects else "No direct subject matches recorded")
    with col3:
        st.metric("Matched interests", len(matched_interests))
        st.write(", ".join(matched_interests) if matched_interests else "No direct interest matches recorded")
    if career:
        required_skills = [SKILL_ID_TO_NAME.get(skill, skill) for skill in career.get("required_skills", [])]
        gaps = [skill for skill in required_skills if skill not in matched_skills]
        if gaps:
            st.caption("Potential skills to develop: " + ", ".join(gaps))
        else:
            st.caption("The current knowledge base shows no additional listed skill gaps for this career.")


def resources_for_step(skill_id, career):
    field = career.get("field", "")
    matches = []
    for resource in LEARNING_RESOURCES:
        skill_match = skill_id in resource.get("skill_ids", [])
        field_match = field in resource.get("career_fields", []) or "All fields" in resource.get("career_fields", [])
        if skill_match and field_match:
            matches.append(resource)
    return matches


def get_pathway(career_id, profile):
    return plan_career_pathway(career_id, profile.get("skills", []))


# ---------- PAGES ----------
def welcome():
    html('<div class="hero"><h1>Discover your career potential.</h1><p>Answer a few questions, see which careers suit you, and get a clear plan for the skills to learn next.</p></div>')
    left, _ = st.columns([1, 3])
    with left:
        button("Get started", "Career Assessment", type="primary")
    grid([
        "<h3>Guided assessment</h3><p>Tell us about your education, subjects, skills and interests.</p>",
        "<h3>AI career matches</h3><p>Compare career options using profile matching and constraint-based shortlisting.</p>",
        "<h3>Learning roadmap</h3><p>Use A* search to build a prerequisite-aware skill learning sequence.</p>",
    ])


def dashboard():
    if not ss.assessment:
        header("Your dashboard", "Complete the assessment to activate your personalised career analysis.")
        grid([
            f'<p>Careers in knowledge base</p><div class="big">{len(CAREERS)}</div>',
            f'<p>Fields covered</p><div class="big">{len(FIELD_OPTIONS)}</div>',
            f'<p>Skills in knowledge base</p><div class="big">{len(SKILL_RECORDS)}</div>',
        ])
        button("Start career assessment", "Career Assessment", type="primary")
        return

    name = ss.profile.get("name", "").strip()
    header(f"Welcome back, {name.split()[0]}" if name else "Welcome back", "Your dashboard is generated from your saved assessment answers.")
    profile = current_profile()
    ranked = get_ranked_careers(profile)
    best = ranked[0] if ranked else None
    grid([
        '<p>Assessment</p><div class="big">Complete</div>',
        f'<p>Best match</p><div class="big">{round(best["match_score"])}%' if best else '<p>Best match</p><div class="big">—</div>',
        f'<p>Skills selected</p><div class="big">{len(profile["skills"])}</div>',
        f'<p>Careers analysed</p><div class="big">{len(ranked)}</div>',
    ])
    a, b, c = st.columns(3)
    with a:
        button("Review assessment", "Career Assessment", type="primary")
    with b:
        button("Analyse skills", "Skills Analysis")
    with c:
        button("Open roadmap", "Career Roadmap")
    st.subheader("Recommended careers")
    career_cards(ranked[:3], profile)
    if best:
        st.subheader("Why this career matched")
        show_match_evidence(best, profile)
        show_rule_evaluation(best, profile)


def assessment():
    header("Career assessment", "Your answers are used by the recommendation and pathway algorithms.")
    step_title, questions = STEPS[ss.step]
    st.progress((ss.step + 1) / len(STEPS), text=f"Step {ss.step + 1} of {len(STEPS)}: {step_title}")

    for key, question, options, multi in questions:
        widget_key = f"assessment_{key}"
        if widget_key not in ss:
            previous = ss.answers.get(key, [] if multi else None)
            ss[widget_key] = previous
        if multi:
            selected = st.multiselect(question, options, key=widget_key)
        else:
            selected = st.selectbox(question, options, index=None, placeholder="Select an option", key=widget_key)
        ss.answers[key] = selected

    ready = all(bool(ss.answers.get(question[0])) for question in questions)
    left, _, right = st.columns([1, 2, 1])
    with left:
        st.button("Previous", on_click=move, args=(-1,), disabled=ss.step == 0, width="stretch")
    with right:
        if ss.step < len(STEPS) - 1:
            st.button("Continue", on_click=move, args=(1,), disabled=not ready, type="primary", width="stretch")
        elif st.button("See my matches", disabled=not ready, type="primary", width="stretch"):
            ss.assessment = dict(ss.answers)
            ss.page = "Career Recommendations"
            st.rerun()


def recommendations():
    header("Career recommendations", "Ranked using your profile, then filtered through a constraint satisfaction problem (CSP).")
    if not ss.assessment:
        st.info("Complete the assessment first. The recommendation engine needs your education, subjects, skills and interests.")
        button("Go to assessment", "Career Assessment", type="primary")
        return

    profile = current_profile()
    with st.expander("Shortlist constraints", expanded=False):
        excluded_fields = st.multiselect("Fields to exclude", FIELD_OPTIONS, key="excluded_fields")
        max_per_field = st.slider("Maximum careers from one field", 0, 5, 2, help="0 means no limit.")
        minimum_score = st.slider("Minimum match score", 0, 100, 0)
        shortlist_size = st.slider("Number of careers in shortlist", 3, 10, 5)

    constraints = {
        "excluded_fields": excluded_fields,
        "max_per_field": max_per_field,
        "minimum_score": minimum_score,
    }
    result = get_shortlist(profile, constraints=constraints, size=shortlist_size)
    st.caption(f"CSP status: {result['status'].replace('_', ' ').title()} · {result['returned_count']} of {shortlist_size} requested careers selected")
    if result["status"] != "satisfied":
        st.warning(result["message"])
    else:
        st.success("The shortlist satisfies the active constraints.")

    selected_careers = result["selected_careers"]
    if selected_careers:
        field_counts = {}
        for item in selected_careers:
            field_name = item.get("field", "Other")
            field_counts[field_name] = field_counts.get(field_name, 0) + 1
        metric_cols = st.columns(3)
        metric_cols[0].metric("Careers selected", len(selected_careers))
        metric_cols[1].metric("Different fields", len(field_counts))
        metric_cols[2].metric("Maximum per field", max(field_counts.values()))
        with st.expander("How the CSP shortlist was formed", expanded=False):
            st.write("The recommendation engine first ranks careers by profile match. The CSP then selects a shortlist while applying the constraints below.")
            st.write("**Excluded fields:**", ", ".join(excluded_fields) if excluded_fields else "None")
            st.write("**Maximum careers per field:**", "No limit" if max_per_field == 0 else max_per_field)
            st.write("**Minimum match score:**", f"{minimum_score}%")
            st.write("**Selected careers by field:**")
            for field_name, count in sorted(field_counts.items()):
                st.write(f"- {field_name}: {count}")
    career_cards(selected_careers, profile)

    if selected_careers:
        st.subheader("Compare careers")
        selected = result["selected_careers"]
        options = {item["career_name"]: item for item in selected}
        first_col, second_col = st.columns(2)
        with first_col:
            first_name = st.selectbox("First career", list(options), key="compare_first")
        with second_col:
            second_options = [name for name in options if name != first_name] or list(options)
            second_name = st.selectbox("Second career", second_options, key="compare_second")
        compare_cols = st.columns(2)
        for col, name in zip(compare_cols, [first_name, second_name]):
            with col:
                item = options[name]
                st.markdown(f"### {escape(name)}")
                st.metric("Match score", f"{item['match_score']:.1f}%")
                st.write(item.get("description", ""))
                show_match_evidence(item, profile)
                st.write("**Skills to develop:**", ", ".join(SKILL_ID_TO_NAME.get(skill, skill) for skill in item.get("skills_to_develop", [])) or "No listed gaps")
                with st.expander("Explain this match using IF–THEN rules"):
                    show_rule_evaluation(item, profile)


def skills():
    header("Skills analysis", "Compare your selected skills with the requirements of a career in the knowledge base.")
    if not ss.assessment:
        st.info("Complete the assessment first so the system knows which skills you already have.")
        button("Go to assessment", "Career Assessment", type="primary")
        return

    profile = current_profile()
    career_names = [career["name"] for career in CAREERS]
    chosen_name = st.selectbox("Choose a target career", career_names, key="skills_target_career")
    career = next(item for item in CAREERS if item["name"] == chosen_name)
    current_ids = set(profile["skills"])
    required_ids = career.get("required_skills", [])
    rows = []
    for skill_id in required_ids:
        skill = SKILL_BY_ID.get(skill_id, {"name": skill_id})
        rows.append((skill["name"], 100 if skill_id in current_ids else 0, skill_id))

    if rows:
        fig = go.Figure()
        fig.add_bar(y=[row[0] for row in rows], x=[row[1] for row in rows], name="Current skill", orientation="h", marker_color="#5B4BDB")
        fig.update_layout(height=max(300, len(rows) * 55), margin=dict(l=0, r=0, t=10, b=0), paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", yaxis_autorange="reversed", xaxis_range=[0, 100], xaxis_title="Current status (%)")
        st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
        st.subheader("Skill gap")
        for name, level, skill_id in rows:
            status = "Already selected" if level else "Needs development"
            st.write(f"**{name}:** {status}")
    else:
        st.info("No required skills are listed for this career in the current dataset.")

    st.caption("This view shows whether a skill was selected in your assessment. It does not measure proficiency or certify competence.")


def roadmap():
    header("Career roadmap", "A* search creates a prerequisite-aware learning sequence for your selected career.")
    if not ss.assessment:
        st.info("Complete the assessment first to build a personalised roadmap.")
        button("Go to assessment", "Career Assessment", type="primary")
        return

    profile = current_profile()
    recommended = get_ranked_careers(profile)
    default_ids = [item["career_id"] for item in recommended[:10]]
    career_ids = default_ids + [career["id"] for career in CAREERS if career["id"] not in default_ids]
    selected_id = st.selectbox(
        "Choose a career for your roadmap",
        career_ids,
        format_func=lambda career_id: CAREER_BY_ID[career_id]["name"],
        key="roadmap_career_id",
    )
    career = CAREER_BY_ID[selected_id]

    try:
        result = get_pathway(selected_id, profile)
    except Exception as error:
        st.error(f"The pathway could not be generated: {error}")
        return

    st.markdown(f"### {escape(career['name'])}")
    st.write(career.get("description", ""))
    st.caption(f"Search algorithm: {result.get('search_algorithm', 'A*')} · States explored: {result.get('states_explored', 0)} · Learning steps: {result.get('total_steps', 0)}")
    with st.expander("How A* builds this roadmap"):
        st.write("A* searches for a low-cost sequence of skills. It considers the skills you already selected, follows prerequisite relationships, and estimates remaining work with a heuristic.")
        st.write("**Skills already selected:**", ", ".join(SKILL_ID_TO_NAME.get(skill, skill) for skill in profile.get("skills", [])) or "None selected")
        st.write("**Target career:**", career.get("name", "Selected career"))
        st.caption("The roadmap is a suggested learning order based on the current knowledge base; it is not a certification or guaranteed qualification plan.")
    if result["status"] == "already_complete":
        st.success(result["message"])
    elif result["status"] != "success":
        st.warning(result["message"])
    else:
        html('<div class="line">' + "".join(
            f'<div class="card"><h3>Step {step["step"]}: {escape(step["skill_name"])}</h3>'
            f'<p>{escape(step.get("description", ""))}</p>'
            f'<span class="tag">{escape(step.get("category", "Skill"))}</span></div>'
            for step in result["learning_steps"]
        ) + "</div>")

        st.subheader("Suggested learning resources")
        shown_resource_ids = set()
        for step in result["learning_steps"]:
            matches = resources_for_step(step["skill_id"], career)
            if matches:
                with st.expander(f"{step['skill_name']} — learning resources"):
                    for resource in matches:
                        if resource["id"] in shown_resource_ids:
                            continue
                        shown_resource_ids.add(resource["id"])
                        st.markdown(f"**[{resource['name']}]({resource['url']})** · {resource.get('cost', 'Check provider')}")
                        st.caption(resource.get("notes", ""))
        if not shown_resource_ids:
            st.info("No learning resource in the current dataset is directly tagged to these missing skills and this career field.")

    # Show the broad pathway reference matching the selected country and stage.
    country = profile.get("country_scope", "Pakistan")
    stage = profile.get("education_level", "Intermediate")
    pathway_id = f"PK_{'INTERMEDIATE' if stage == 'Intermediate' else 'UNIVERSITY'}" if country == "Pakistan" else f"INTL_{'INTERMEDIATE' if stage == 'Intermediate' else 'UNIVERSITY'}"
    pathway = next((item for item in QUALIFICATION_PATHWAYS if item.get("id") == pathway_id), None)
    if pathway:
        st.subheader("General qualification pathway")
        st.write(pathway.get("description", ""))
        st.warning("This is general guidance, not an admission or licensing decision. Verify current requirements with the relevant institution and authority.")
        with st.expander("Requirements to verify"):
            for requirement in pathway.get("requirements_to_verify", []):
                st.write(f"- {requirement}")


def profile():
    header("Your profile", "Your assessment answers are used by the AI components for this session.")
    p = ss.profile
    info, settings = st.tabs(["Details", "Settings"])
    with info:
        with st.form("profile_form"):
            name = st.text_input("Full name", p.get("name", ""))
            st.text_input("Education level", (ss.assessment or {}).get("level", "Not completed"), disabled=True)
            st.text_input("Study or work location", (ss.assessment or {}).get("country", "Not completed"), disabled=True)
            if st.form_submit_button("Save profile", type="primary"):
                ss.profile = {"name": name}
                st.success("Profile saved.")
        if ss.assessment:
            with st.expander("Assessment information"):
                st.write("**Subjects:**", ", ".join(ss.assessment.get("subjects", [])) or "None selected")
                st.write("**Skills:**", ", ".join(ss.assessment.get("skills", [])) or "None selected")
                st.write("**Interests:**", ", ".join(ss.assessment.get("interests", [])) or "None selected")
    with settings:
        for key, label in [("mail", "Email me roadmap reminders"), ("share", "Include my profile in recommendations")]:
            ss[key] = st.toggle(label, value=ss.get(key, False))
        st.caption("These settings are visual only; email reminders and profile sharing are not connected.")


# ---------- INTRO SCREEN ----------
def enter():
    ss.intro_done = True


if not ss.get("intro_done"):
    st.markdown('<div class="intro"><div class="orb"><i></i><i></i><i></i></div><h1>CareerGuide AI</h1><p>Your next step starts here.</p></div>', unsafe_allow_html=True)
    _, mid, _ = st.columns([2, 1, 2])
    mid.button("Begin", on_click=enter, type="primary", width="stretch")
    st.stop()


# ---------- NAVIGATION ----------
PAGES = {
    "Welcome": (welcome, "home"),
    "Dashboard": (dashboard, "dashboard"),
    "Career Assessment": (assessment, "checklist"),
    "Career Recommendations": (recommendations, "work"),
    "Skills Analysis": (skills, "bar_chart"),
    "Career Roadmap": (roadmap, "route"),
    "User Profile": (profile, "person"),
}
GROUPS = {
    "Overview": ["Welcome", "Dashboard"],
    "Your career": ["Career Assessment", "Career Recommendations", "Skills Analysis", "Career Roadmap"],
    "Account": ["User Profile"],
}

with st.sidebar:
    html(
        '<div class="brand">'
        '<div class="logo">CG</div>'
        '<div><b>CareerGuide AI</b><small>Your career companion</small></div>'
        '</div>'
    )
    for group, pages in GROUPS.items():
        html(f'<div class="group">{group}</div>')
        for page_name in pages:
            st.button(
                page_name,
                key="nav_" + page_name.replace(" ", "_"),
                icon=f":material/{PAGES[page_name][1]}:",
                on_click=goto,
                args=(page_name,),
                type="primary" if ss.page == page_name else "tertiary",
                width="stretch",
            )
    display_name = ss.profile.get("name") or "Guest student"
    account_status = "Assessment complete" if ss.assessment else "Assessment not finished"
    html(
        f'<div class="user"><div class="avatar">{escape(display_name[0].upper())}</div>'
        f'<div><b>{escape(display_name)}</b><small>{account_status}</small></div></div>'
    )

if not DATA["validation"]["valid"]:
    with st.sidebar:
        st.warning(f"Knowledge base validation found {len(DATA['validation']['errors'])} issue(s).")

PAGES[ss.page][0]()
