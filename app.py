import streamlit as st
import pandas as pd

# ------------------------------------------------------------
# Fabric Type & End-Use Recommender
# A beginner-friendly, rule-based Textile Engineering project
# ------------------------------------------------------------

st.set_page_config(
    page_title="Fabric Type & End-Use Recommender",
    page_icon="🧵",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Textile-inspired interface styling
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(180deg, #f8f6f0 0%, #f3f6f3 100%);
        color: #263b3a;
    }
    [data-testid="stHeader"] { background: rgba(248, 246, 240, 0.85); }
    [data-testid="stSidebar"] {
        background: #e9eee8;
        border-right: 1px solid #d8e0d8;
    }
    .hero {
        background: linear-gradient(120deg, #e8eee8 0%, #e8eff3 100%);
        border: 1px solid #d7e1dc;
        border-radius: 20px;
        padding: 2rem 2.2rem;
        margin-bottom: 1.2rem;
    }
    .eyebrow {
        color: #547a70;
        font-size: 0.78rem;
        font-weight: 700;
        letter-spacing: 0.12em;
        text-transform: uppercase;
    }
    .hero h1 {
        color: #23443e;
        font-size: clamp(2rem, 4vw, 3.1rem);
        margin: 0.35rem 0 0.65rem 0;
        line-height: 1.12;
    }
    .hero p { color: #526762; font-size: 1.05rem; max-width: 850px; }
    .fabric-card {
        background: #fffefa;
        border: 1px solid #dfe5df;
        border-radius: 16px;
        padding: 1.1rem 1.2rem;
        margin-bottom: 0.9rem;
        min-height: 100%;
    }
    .score {
        color: #287767;
        font-size: 2rem;
        font-weight: 750;
        line-height: 1.1;
    }
    .small-label {
        color: #71817b;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.06em;
    }
    .best-tag {
        display: inline-block;
        background: #dceee5;
        color: #23664f;
        border-radius: 999px;
        padding: 0.25rem 0.65rem;
        font-size: 0.76rem;
        font-weight: 700;
    }
    .info-note {
        background: #edf3f5;
        border-left: 4px solid #8eafbd;
        border-radius: 8px;
        padding: 0.8rem 1rem;
        color: #435b64;
    }
    div.stButton > button[kind="primary"] {
        background: #397c6d;
        border: 1px solid #397c6d;
        border-radius: 10px;
        min-height: 2.8rem;
        font-weight: 650;
    }
    div.stButton > button[kind="primary"]:hover {
        background: #2d6659;
        border-color: #2d6659;
    }
    h2, h3 { color: #294c43; }
    </style>
    """,
    unsafe_allow_html=True,
)

# All score values are heuristic project rules, not laboratory test results.
FABRIC_DATA = {
    "Poplin": {
        "construction": "Woven",
        "structure": "Usually plain weave",
        "feel": "Smooth and crisp",
        "properties": ["Lightweight options", "Smooth surface", "Good air movement in suitable constructions", "Generally low stretch"],
        "garments": ["Shirts", "Dresses", "Uniforms", "Lightweight trousers"],
        "season": "Summer and all-season use, depending on fibre and weight",
        "comfort": "Light and smooth; usually comfortable in warm weather",
        "composition": "Often cotton, polyester, or a blend",
        "season_scores": {"Summer": 25, "Winter": 5, "All Season": 20},
        "garment_scores": {"Shirt": 35, "T-shirt": 15, "Jeans": 0, "Hoodie": 0, "Dress": 25, "Jacket": 5, "Trousers": 15},
        "comfort_scores": {"Soft": 15, "Breathable": 23, "Stretchable": 3, "Warm": 2, "Lightweight": 25},
        "feel_scores": {"Smooth": 15, "Structured": 12, "Cozy": 2, "Soft": 10},
    },
    "Denim": {
        "construction": "Woven",
        "structure": "Usually twill weave",
        "feel": "Firm and structured",
        "properties": ["Durable", "Good abrasion resistance in many constructions", "Structured appearance", "Usually limited stretch unless blended with elastane"],
        "garments": ["Jeans", "Jackets", "Skirts", "Trousers"],
        "season": "All-season use; weight affects warmth and comfort",
        "comfort": "Firm and durable; heavier versions can feel warm",
        "composition": "Often cotton or cotton blends; some denim includes elastane",
        "season_scores": {"Summer": 10, "Winter": 20, "All Season": 25},
        "garment_scores": {"Shirt": 10, "T-shirt": 0, "Jeans": 35, "Hoodie": 10, "Dress": 20, "Jacket": 35, "Trousers": 30},
        "comfort_scores": {"Soft": 8, "Breathable": 10, "Stretchable": 5, "Warm": 15, "Lightweight": 5},
        "feel_scores": {"Smooth": 4, "Structured": 15, "Cozy": 6, "Soft": 5},
    },
    "Jersey": {
        "construction": "Knitted",
        "structure": "Usually weft-knit jersey structure",
        "feel": "Soft and flexible",
        "properties": ["Stretchable because of its knit structure", "Soft handle", "Comfortable for movement", "Breathability varies with fibre and weight"],
        "garments": ["T-shirts", "Casual dresses", "Tops", "Comfortable everyday wear"],
        "season": "Summer or all-season use, depending on fibre and weight",
        "comfort": "Flexible, soft and easy to move in",
        "composition": "Often cotton, polyester, viscose, or blends",
        "season_scores": {"Summer": 20, "Winter": 15, "All Season": 25},
        "garment_scores": {"Shirt": 10, "T-shirt": 35, "Jeans": 0, "Hoodie": 15, "Dress": 30, "Jacket": 5, "Trousers": 10},
        "comfort_scores": {"Soft": 25, "Breathable": 20, "Stretchable": 25, "Warm": 8, "Lightweight": 20},
        "feel_scores": {"Smooth": 12, "Structured": 3, "Cozy": 10, "Soft": 15},
    },
    "Fleece": {
        "construction": "Usually knitted",
        "structure": "Often a knitted fabric with a raised or brushed surface",
        "feel": "Soft, fluffy and cozy",
        "properties": ["Good thermal insulation", "Soft raised surface", "Warm for its weight", "Breathability varies by construction"],
        "garments": ["Hoodies", "Sweatshirts", "Warm jackets", "Winter clothing"],
        "season": "Mainly winter and cool weather",
        "comfort": "Warm, soft and insulating",
        "composition": "Often polyester; cotton blends are also available",
        "season_scores": {"Summer": 0, "Winter": 25, "All Season": 5},
        "garment_scores": {"Shirt": 0, "T-shirt": 5, "Jeans": 0, "Hoodie": 35, "Dress": 0, "Jacket": 30, "Trousers": 5},
        "comfort_scores": {"Soft": 25, "Breathable": 5, "Stretchable": 10, "Warm": 25, "Lightweight": 10},
        "feel_scores": {"Smooth": 3, "Structured": 5, "Cozy": 15, "Soft": 15},
    },
    "Linen": {
        "construction": "Woven",
        "structure": "Often plain weave",
        "feel": "Natural and slightly textured",
        "properties": ["Lightweight options", "High moisture absorbency", "Good breathability", "Low natural stretch and a tendency to crease"],
        "garments": ["Summer shirts", "Dresses", "Trousers", "Casual clothing"],
        "season": "Especially suitable for warm weather",
        "comfort": "Cool, breathable and comfortable in warm conditions",
        "composition": "Made from flax fibres; blends are also available",
        "season_scores": {"Summer": 25, "Winter": 5, "All Season": 15},
        "garment_scores": {"Shirt": 30, "T-shirt": 10, "Jeans": 5, "Hoodie": 0, "Dress": 35, "Jacket": 5, "Trousers": 30},
        "comfort_scores": {"Soft": 12, "Breathable": 25, "Stretchable": 2, "Warm": 0, "Lightweight": 25},
        "feel_scores": {"Smooth": 6, "Structured": 8, "Cozy": 4, "Soft": 10},
    },
}

SEASON_OPTIONS = ["Summer", "Winter", "All Season"]
GARMENT_OPTIONS = ["Shirt", "T-shirt", "Jeans", "Hoodie", "Dress", "Jacket", "Trousers"]
COMFORT_OPTIONS = ["Soft", "Breathable", "Stretchable", "Warm", "Lightweight"]
FEEL_OPTIONS = ["Smooth", "Structured", "Cozy", "Soft"]


def calculate_recommendations(season, garment, comfort, feel):
    """Return all fabrics scored out of 100, sorted from highest to lowest."""
    results = []

    for fabric_name, data in FABRIC_DATA.items():
        season_points = data["season_scores"][season]
        garment_points = data["garment_scores"][garment]
        comfort_points = data["comfort_scores"][comfort]
        feel_points = data["feel_scores"][feel]
        total = season_points + garment_points + comfort_points + feel_points

        results.append({
            "Fabric": fabric_name,
            "Score": total,
            "Season points": season_points,
            "Garment points": garment_points,
            "Comfort points": comfort_points,
            "Feel points": feel_points,
            "Why recommended": build_explanation(
                fabric_name, season, garment, comfort, feel,
                season_points, garment_points, comfort_points, feel_points
            ),
        })

    # Stable sorting keeps the original fabric order when scores are tied.
    results.sort(key=lambda item: item["Score"], reverse=True)
    return results


def build_explanation(
    fabric_name, season, garment, comfort, feel,
    season_points, garment_points, comfort_points, feel_points
):
    """Create a short explanation using the user's actual selections."""
    data = FABRIC_DATA[fabric_name]
    matched = []

    if garment_points >= 25:
        matched.append(f"it is commonly used for {garment.lower()} garments")
    elif garment_points >= 15:
        matched.append(f"it can be used for {garment.lower()} garments")

    if comfort_points >= 20:
        comfort_reason = {
            "Soft": "its soft handle supports your comfort preference",
            "Breathable": "its construction or typical properties support breathability",
            "Stretchable": "its structure or construction can provide useful stretch",
            "Warm": "its properties can help provide warmth",
            "Lightweight": "lightweight versions can support comfortable wear",
        }[comfort]
        matched.append(comfort_reason)

    if feel_points >= 12:
        feel_reason = {
            "Smooth": "its surface can provide a smooth feel",
            "Structured": "it can provide the structured feel you prefer",
            "Cozy": "its surface can provide a cozy feel",
            "Soft": "it can provide the soft feel you prefer",
        }[feel]
        matched.append(feel_reason)

    if season_points >= 20:
        matched.append(f"it is a suitable option for {season.lower()} use")

    if not matched:
        matched.append("it has the highest overall score among the five available fabrics")

    explanation = f"{fabric_name} is recommended because " + "; ".join(matched) + "."
    return explanation


def score_label(score):
    if score >= 85:
        return "Excellent match"
    if score >= 70:
        return "Good match"
    if score >= 50:
        return "Moderate match"
    return "Low match"


# ------------------------------------------------------------
# Sidebar navigation
# ------------------------------------------------------------
st.sidebar.markdown("## 🧵 FABRICA")
st.sidebar.caption("Fabric Type & End-Use Recommender")
page = st.sidebar.radio(
    "Navigate",
    ["Home", "Fabric Selection", "Recommendations", "Fabric Details", "Fabric Comparison", "About Project"],
    key="navigation",
)
st.sidebar.markdown("---")
st.sidebar.caption("A Textile Engineering student project")
st.sidebar.caption("Python • Streamlit • Rule-based scoring")

# Keep submitted selections in session state so the results remain available
# while the user moves between pages.
if "submitted_preferences" not in st.session_state:
    st.session_state.submitted_preferences = None
if "recommendation_results" not in st.session_state:
    st.session_state.recommendation_results = None

# ------------------------------------------------------------
# Home
# ------------------------------------------------------------
if page == "Home":
    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">Textile Engineering • Fabric Selection Tool</div>
            <h1>Fabric Type &amp; End-Use Recommender</h1>
            <p>
                Find a suitable fabric for your garment by matching the season,
                garment type, comfort preference and fabric feel with common
                textile properties.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1.35, 1])
    with left:
        st.subheader("Choose fabric with more confidence")
        st.write(
            "This application compares five common fabrics: Poplin, Denim, "
            "Jersey, Fleece and Linen. It uses a simple scoring method to show "
            "the three closest matches and explains why they may suit your needs."
        )
        st.info(
            "How to use: open Fabric Selection, answer four short questions, "
            "and select Recommend Fabric. Your results will appear in the Recommendations section."
        )
        if st.button("Start fabric selection", type="primary", use_container_width=True):
            st.session_state["navigation"] = "Fabric Selection"
            st.rerun()
    with right:
        st.markdown(
            """
            <div class="fabric-card">
                <div class="small-label">Inside the application</div>
                <h3>5 fabric types</h3>
                <p>Poplin • Denim • Jersey • Fleece • Linen</p>
                <hr>
                <h3>4 user preferences</h3>
                <p>Season • Garment • Comfort • Fabric feel</p>
                <hr>
                <h3>3 recommendations</h3>
                <p>Ranked by a compatibility score out of 100.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.subheader("Explore the five fabrics")
    cols = st.columns(5)
    short_descriptions = {
        "Poplin": "Lightweight, smooth and woven",
        "Denim": "Durable, woven and structured",
        "Jersey": "Knitted, soft and stretchable",
        "Fleece": "Soft, warm and insulating",
        "Linen": "Lightweight and breathable",
    }
    for col, name in zip(cols, FABRIC_DATA):
        with col:
            st.markdown(
                f"""
                <div class="fabric-card">
                    <h4>{name}</h4>
                    <p style="font-size:0.88rem;color:#63756f;">{short_descriptions[name]}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

# ------------------------------------------------------------
# Fabric Selection
# ------------------------------------------------------------
elif page == "Fabric Selection":
    st.markdown('<div class="eyebrow">Step 1 • Tell us what you need</div>', unsafe_allow_html=True)
    st.title("Fabric Selection")
    st.write("Choose one answer for each question. The system will compare your choices with all five fabrics.")

    with st.form("fabric_selection_form"):
        col1, col2 = st.columns(2)
        with col1:
            season = st.selectbox("1. Which season are you choosing fabric for?", SEASON_OPTIONS, key="season")
            garment = st.selectbox("2. What type of garment do you want to make?", GARMENT_OPTIONS, key="garment")
        with col2:
            comfort = st.selectbox("3. What type of comfort do you prefer?", COMFORT_OPTIONS, key="comfort")
            feel = st.selectbox("4. What is your preferred fabric feel?", FEEL_OPTIONS, key="feel")

        submitted = st.form_submit_button("✨ Recommend Fabric", type="primary", use_container_width=True)

    if submitted:
        preferences = {
            "Season": season,
            "Garment Type": garment,
            "Comfort Preference": comfort,
            "Fabric Feel": feel,
        }
        st.session_state.submitted_preferences = preferences
        st.session_state.recommendation_results = calculate_recommendations(
            season, garment, comfort, feel
        )
        st.success("Your preferences have been saved. Open Recommendations to see your results.")
        st.markdown("**Your selections**")
        st.write(
            f"Season: **{season}**  ·  Garment: **{garment}**  ·  "
            f"Comfort: **{comfort}**  ·  Fabric feel: **{feel}**"
        )

    if st.session_state.submitted_preferences:
        st.caption("Your latest submitted preferences are saved for this session.")
        st.json(st.session_state.submitted_preferences)

# ------------------------------------------------------------
# Recommendations
# ------------------------------------------------------------
elif page == "Recommendations":
    st.markdown('<div class="eyebrow">Step 2 • Your results</div>', unsafe_allow_html=True)
    st.title("Your Fabric Recommendations")

    if not st.session_state.recommendation_results:
        st.warning("No recommendation is available yet. Go to Fabric Selection and submit your answers first.")
        if st.button("Go to Fabric Selection", type="primary"):
            st.session_state["navigation"] = "Fabric Selection"
            st.rerun()
    else:
        preferences = st.session_state.submitted_preferences
        results = st.session_state.recommendation_results
        st.markdown(
            f"**Your preferences:** {preferences['Season']} · {preferences['Garment Type']} · "
            f"{preferences['Comfort Preference']} · {preferences['Fabric Feel']}"
        )
        st.caption("The percentage is a rule-based compatibility score, not a laboratory test result.")

        for index, result in enumerate(results[:3], start=1):
            name = result["Fabric"]
            data = FABRIC_DATA[name]
            with st.container(border=True):
                title_col, score_col = st.columns([3, 1])
                with title_col:
                    st.subheader(f"{index}. {name}")
                    if index == 1:
                        st.markdown('<span class="best-tag">TOP MATCH</span>', unsafe_allow_html=True)
                    st.caption(score_label(result["Score"]))
                with score_col:
                    st.markdown(
                        f'<div class="small-label">Compatibility</div><div class="score">{result["Score"]}%</div>',
                        unsafe_allow_html=True,
                    )
                st.progress(result["Score"] / 100)
                st.write(result["Why recommended"])

                prop_col, use_col = st.columns(2)
                with prop_col:
                    st.markdown("**Main textile properties**")
                    for prop in data["properties"]:
                        st.markdown(f"- {prop}")
                with use_col:
                    st.markdown("**Suitable garments**")
                    st.write(", ".join(data["garments"]))
                    st.markdown("**Seasonal suitability**")
                    st.write(data["season"])
                    st.markdown("**Comfort characteristics**")
                    st.write(data["comfort"])

                with st.expander("View score breakdown"):
                    st.write(
                        f"- Season: {result['Season points']}/25\n"
                        f"- Garment type: {result['Garment points']}/35\n"
                        f"- Comfort: {result['Comfort points']}/25\n"
                        f"- Fabric feel: {result['Feel points']}/15"
                    )

        st.subheader("Compatibility score chart")
        chart_data = pd.DataFrame(
            [{"Fabric": item["Fabric"], "Compatibility (%)": item["Score"]} for item in results]
        ).set_index("Fabric")
        st.bar_chart(chart_data, y="Compatibility (%)", color="#6D9F91", height=300)

        st.markdown(
            '<div class="info-note">A higher score means a closer match to the selected preferences. '
            'The scores are based on simple project rules and do not replace fabric testing or expert selection.</div>',
            unsafe_allow_html=True,
        )

# ------------------------------------------------------------
# Fabric Details
# ------------------------------------------------------------
elif page == "Fabric Details":
    st.markdown('<div class="eyebrow">Textile knowledge library</div>', unsafe_allow_html=True)
    st.title("Fabric Details")
    st.write("Explore the general construction, properties and common uses of each fabric.")

    selected_fabric = st.selectbox("Choose a fabric to explore", list(FABRIC_DATA.keys()))
    data = FABRIC_DATA[selected_fabric]

    st.markdown(f"## {selected_fabric}")
    metric1, metric2, metric3 = st.columns(3)
    metric1.metric("Construction", data["construction"])
    metric2.metric("Structure", data["structure"])
    metric3.metric("Typical feel", data["feel"])

    left, right = st.columns(2)
    with left:
        st.markdown("### Main properties")
        for prop in data["properties"]:
            st.markdown(f"- {prop}")
        st.markdown("### Fibre composition")
        st.write(data["composition"])
    with right:
        st.markdown("### Common end-uses")
        for garment_item in data["garments"]:
            st.markdown(f"- {garment_item}")
        st.markdown("### Seasonal suitability")
        st.write(data["season"])
        st.markdown("### Comfort characteristics")
        st.write(data["comfort"])

    st.caption(
        "Note: Fabric properties can change with fibre content, yarn, fabric weight (GSM), "
        "construction and finishing."
    )

# ------------------------------------------------------------
# Fabric Comparison
# ------------------------------------------------------------
elif page == "Fabric Comparison":
    st.markdown('<div class="eyebrow">Compare the materials</div>', unsafe_allow_html=True)
    st.title("Fabric Comparison")
    st.write("Compare the five fabrics using their general textile characteristics.")

    comparison_rows = []
    for name, data in FABRIC_DATA.items():
        comparison_rows.append({
            "Fabric": name,
            "Construction": data["construction"],
            "Structure": data["structure"],
            "Feel": data["feel"],
            "Main properties": "; ".join(data["properties"]),
            "Common end-uses": ", ".join(data["garments"]),
            "Seasonal suitability": data["season"],
            "Fibre composition": data["composition"],
        })

    comparison_df = pd.DataFrame(comparison_rows).set_index("Fabric")
    st.dataframe(comparison_df, use_container_width=True)

    st.subheader("Compare selected characteristics")
    characteristic = st.selectbox(
        "Choose a characteristic",
        ["Breathability", "Stretchability", "Warmth", "Lightweight suitability", "Softness"],
    )

    # Qualitative guide values for a visual comparison only.
    # They are illustrative ratings, not measured laboratory data.
    characteristic_scores = {
        "Breathability": {"Poplin": 4, "Denim": 2, "Jersey": 4, "Fleece": 2, "Linen": 5},
        "Stretchability": {"Poplin": 1, "Denim": 1, "Jersey": 5, "Fleece": 2, "Linen": 1},
        "Warmth": {"Poplin": 1, "Denim": 3, "Jersey": 2, "Fleece": 5, "Linen": 1},
        "Lightweight suitability": {"Poplin": 5, "Denim": 2, "Jersey": 4, "Fleece": 3, "Linen": 5},
        "Softness": {"Poplin": 3, "Denim": 2, "Jersey": 5, "Fleece": 5, "Linen": 3},
    }
    characteristic_df = pd.DataFrame({
        "Fabric": list(FABRIC_DATA.keys()),
        "Rating (1–5)": [characteristic_scores[characteristic][name] for name in FABRIC_DATA],
    }).set_index("Fabric")
    st.bar_chart(characteristic_df, y="Rating (1–5)", color="#86AEBB", height=280)
    st.caption(
        "The 1–5 chart is a simple qualitative learning guide. Actual fabric performance "
        "depends on its specification and should be measured using suitable textile tests."
    )

# ------------------------------------------------------------
# About Project
# ------------------------------------------------------------
elif page == "About Project":
    st.markdown('<div class="eyebrow">Project information</div>', unsafe_allow_html=True)
    st.title("About Project")
    st.write(
        "Fabric Type & End-Use Recommender is a simple educational application developed "
        "for a Textile Engineering project. It helps users explore suitable fabric choices "
        "according to season, garment type, comfort preference and fabric feel."
    )

    st.subheader("Project objectives")
    objectives = [
        "Introduce five common fabrics and their general properties.",
        "Connect fabric construction and comfort characteristics with garment end-uses.",
        "Use a clear rule-based method to rank fabric options.",
        "Help users compare fabrics before making a basic selection.",
    ]
    for objective in objectives:
        st.markdown(f"- {objective}")

    st.subheader("How the recommendation works")
    st.write(
        "Each fabric receives points for season (25), garment type (35), comfort preference (25) "
        "and fabric feel (15). The points are added to create a score out of 100. The application "
        "then sorts all five fabrics and displays the top three."
    )

    st.subheader("Technologies used")
    st.write("Python, Streamlit and Pandas.")

    st.markdown(
        '<div class="info-note">This application is an educational guide. It uses general '
        'fabric characteristics and rule-based scores, not laboratory measurements. '
        'Real fabric selection should also consider fibre blend, GSM, yarn, construction, '
        'finishing, cost and the intended product specification.</div>',
        unsafe_allow_html=True,
    )

# ------------------------------------------------------------
# Footer and reset
# ------------------------------------------------------------
st.sidebar.markdown("---")
if st.sidebar.button("↻ Reset selections and results", use_container_width=True):
    st.session_state.submitted_preferences = None
    st.session_state.recommendation_results = None
    # Clear widget values so the form returns to its default choices.
    for key in ["season", "garment", "comfort", "feel"]:
        st.session_state.pop(key, None)
    st.rerun()

st.markdown("---")
st.caption("Fabric Type & End-Use Recommender • Educational Textile Engineering Project")
