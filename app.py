import streamlit as st
import pandas as pd

st.set_page_config(page_title="Fabric Recommender", page_icon="🧵", layout="wide")

# ---------- FABRIC MATCHING RULES ----------
FABRICS = {
    "Poplin": {
        "construction": "Woven",
        "properties": ["Lightweight options", "Smooth surface", "Breathable in suitable constructions"],
        "uses": ["Shirts", "Dresses", "Lightweight trousers"],
        "season": {"Summer": 25, "Winter": 5, "All Season": 20},
        "garment": {"Shirt": 35, "T-shirt": 15, "Jeans": 0, "Hoodie": 0, "Dress": 25, "Jacket": 5, "Trousers": 15},
        "comfort": {"Soft": 15, "Breathable": 23, "Stretchable": 3, "Warm": 2, "Lightweight": 25},
        "feel": {"Smooth": 15, "Structured": 12, "Cozy": 2, "Soft": 10},
        "description": "A smooth woven fabric commonly used for shirts and lightweight clothing.",
    },
    "Denim": {
        "construction": "Woven, usually twill",
        "properties": ["Durable", "Structured appearance", "Often firm; stretch depends on blend"],
        "uses": ["Jeans", "Jackets", "Skirts", "Trousers"],
        "season": {"Summer": 10, "Winter": 20, "All Season": 25},
        "garment": {"Shirt": 10, "T-shirt": 0, "Jeans": 35, "Hoodie": 10, "Dress": 20, "Jacket": 35, "Trousers": 30},
        "comfort": {"Soft": 8, "Breathable": 10, "Stretchable": 5, "Warm": 15, "Lightweight": 5},
        "feel": {"Smooth": 4, "Structured": 15, "Cozy": 6, "Soft": 5},
        "description": "A durable woven twill fabric often selected for jeans and jackets.",
    },
    "Jersey": {
        "construction": "Knitted",
        "properties": ["Stretchable knit structure", "Soft handle", "Comfortable for movement"],
        "uses": ["T-shirts", "Tops", "Casual dresses"],
        "season": {"Summer": 20, "Winter": 15, "All Season": 25},
        "garment": {"Shirt": 10, "T-shirt": 35, "Jeans": 0, "Hoodie": 15, "Dress": 30, "Jacket": 5, "Trousers": 10},
        "comfort": {"Soft": 25, "Breathable": 20, "Stretchable": 25, "Warm": 8, "Lightweight": 20},
        "feel": {"Smooth": 12, "Structured": 3, "Cozy": 10, "Soft": 15},
        "description": "A knitted fabric known for flexibility and comfort, often used in T-shirts.",
    },
    "Fleece": {
        "construction": "Usually knitted with a raised or brushed surface",
        "properties": ["Warm", "Soft raised surface", "Good thermal insulation"],
        "uses": ["Hoodies", "Sweatshirts", "Warm jackets"],
        "season": {"Summer": 0, "Winter": 25, "All Season": 5},
        "garment": {"Shirt": 0, "T-shirt": 5, "Jeans": 0, "Hoodie": 35, "Dress": 0, "Jacket": 30, "Trousers": 5},
        "comfort": {"Soft": 25, "Breathable": 5, "Stretchable": 10, "Warm": 25, "Lightweight": 10},
        "feel": {"Smooth": 3, "Structured": 5, "Cozy": 15, "Soft": 15},
        "description": "A soft, warm fabric commonly used for hoodies and winter clothing.",
    },
    "Linen": {
        "construction": "Woven, often plain weave",
        "properties": ["Breathable", "Moisture absorbent", "Lightweight options", "Naturally low stretch"],
        "uses": ["Summer shirts", "Dresses", "Trousers"],
        "season": {"Summer": 25, "Winter": 5, "All Season": 15},
        "garment": {"Shirt": 30, "T-shirt": 10, "Jeans": 5, "Hoodie": 0, "Dress": 35, "Jacket": 5, "Trousers": 30},
        "comfort": {"Soft": 12, "Breathable": 25, "Stretchable": 2, "Warm": 0, "Lightweight": 25},
        "feel": {"Smooth": 6, "Structured": 8, "Cozy": 4, "Soft": 10},
        "description": "A breathable woven fabric made from flax fibres, often chosen for warm-weather garments.",
    },
}

SEASONS = ["Summer", "Winter", "All Season"]
GARMENTS = ["Shirt", "T-shirt", "Jeans", "Hoodie", "Dress", "Jacket", "Trousers"]
COMFORTS = ["Soft", "Breathable", "Stretchable", "Warm", "Lightweight"]
FEELS = ["Smooth", "Structured", "Cozy", "Soft"]

def get_results(season, garment, comfort, feel):
    rows = []
    for fabric, data in FABRICS.items():
        breakdown = {
            "Season": data["season"][season],
            "Garment": data["garment"][garment],
            "Comfort": data["comfort"][comfort],
            "Feel": data["feel"][feel],
        }
        rows.append({
            "Fabric": fabric,
            "Score": sum(breakdown.values()),
            "Breakdown": breakdown,
        })
    return sorted(rows, key=lambda row: row["Score"], reverse=True)

def get_reasons(fabric, prefs, breakdown):
    reasons = []
    if breakdown["Garment"] >= 25:
        reasons.append(f"commonly used for {prefs['Garment'].lower()} garments")
    elif breakdown["Garment"] >= 15:
        reasons.append(f"can be used for {prefs['Garment'].lower()} garments")
    if breakdown["Season"] >= 20:
        reasons.append(f"suitable for {prefs['Season'].lower()} use")
    if breakdown["Comfort"] >= 20:
        reasons.append(f"matches your {prefs['Comfort'].lower()} comfort preference")
    if breakdown["Feel"] >= 12:
        reasons.append(f"offers the {prefs['Feel'].lower()} feel you selected")
    if not reasons:
        reasons.append("has the highest combined score among the available options")
    return f"{fabric} is recommended because it " + ", ".join(reasons) + "."

def label(score):
    if score >= 85: return "Excellent match"
    if score >= 70: return "Good match"
    if score >= 50: return "Moderate match"
    return "Low match"

# ---------- SIMPLE, HIGH-CONTRAST UI ----------
st.markdown("""
<style>
.stApp {background:#f4f8f6;color:#173b38;}
[data-testid="stSidebar"] {background:#e4f0ea;border-right:1px solid #c9ddd3;}
h1,h2,h3 {color:#143f3a !important;font-weight:800 !important;}
p,label {color:#294a45;}
.main-title {font-size:2.35rem;font-weight:850;color:#123f3a;margin:0 0 .3rem;}
.sub-title {font-size:1rem;color:#45645e;margin-bottom:1.2rem;}
.result-card {background:#fff;border:1px solid #cfe0d8;border-radius:17px;padding:1.2rem 1.35rem;margin:.4rem 0 1rem;box-shadow:0 5px 18px rgba(25,65,55,.06);}
.score {font-size:2.35rem;font-weight:850;color:#087f73;}
.tag {font-size:.78rem;text-transform:uppercase;letter-spacing:.1em;color:#08756d;font-weight:800;}
div.stButton>button,button[kind="primary"] {background:#087f73;color:white;border:0;border-radius:11px;min-height:2.9rem;font-weight:800;}
[data-testid="stMetric"] {background:white;border:1px solid #d4e3dc;padding:.8rem;border-radius:12px;}
[data-testid="stMetricValue"] {color:#08756d;}
.student {background:#fff;border:1px solid #c9ddd3;border-radius:12px;padding:.8rem;text-align:center;margin-top:1rem;color:#173b38;}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("## 🧵 FABRIC FINDER")
st.sidebar.markdown("Choose your requirements and get a fabric match.")
st.sidebar.markdown("---")
st.sidebar.markdown("""
<div class="student">
<b>Made by Mahreen Nawaz</b><br>
Roll No. 25TE028
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title">Find the Right Fabric</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Select your requirements below to get an instant recommendation.</div>', unsafe_allow_html=True)

with st.form("fabric_form"):
    left, right = st.columns(2)
    with left:
        season = st.selectbox("Season", SEASONS)
        garment = st.selectbox("Garment type", GARMENTS)
    with right:
        comfort = st.selectbox("Comfort preference", COMFORTS)
        feel = st.selectbox("Fabric feel", FEELS)
    submitted = st.form_submit_button("🔍 Recommend Fabric", type="primary", use_container_width=True)

if submitted:
    prefs = {"Season": season, "Garment": garment, "Comfort": comfort, "Feel": feel}
    st.session_state["fabric_results"] = get_results(season, garment, comfort, feel)
    st.session_state["fabric_prefs"] = prefs

results = st.session_state.get("fabric_results")
prefs = st.session_state.get("fabric_prefs")

if results and prefs:
    best = results[0]
    st.markdown("---")
    st.markdown("## 🏆 Best fabric for your selection")
    st.markdown(f"""
    <div class="result-card">
      <div class="tag">Best match</div>
      <h2 style="margin:.3rem 0;">{best['Fabric']}</h2>
      <div class="score">{best['Score']} / 100</div>
      <b>{label(best['Score'])}</b>
      <p>{get_reasons(best['Fabric'], prefs, best['Breakdown'])}</p>
    </div>
    """, unsafe_allow_html=True)
    st.progress(best["Score"] / 100)

    st.markdown("## Other suitable fabrics")
    cols = st.columns(2)
    for i, item in enumerate(results[1:3]):
        with cols[i]:
            st.markdown(f"""
            <div class="result-card">
              <div class="tag">Alternative {i+1}</div>
              <h3>{item['Fabric']}</h3>
              <div class="score">{item['Score']}%</div>
              <b>{label(item['Score'])}</b>
              <p>{get_reasons(item['Fabric'], prefs, item['Breakdown'])}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("## Fabric score comparison")
    chart = pd.DataFrame(
        [{"Fabric": item["Fabric"], "Compatibility (%)": item["Score"]} for item in results]
    ).set_index("Fabric")
    st.bar_chart(chart, y="Compatibility (%)", color="#16877c", height=270)

    with st.expander("View score details"):
        table = []
        for item in results:
            table.append({
                "Fabric": item["Fabric"],
                "Season / 25": item["Breakdown"]["Season"],
                "Garment / 35": item["Breakdown"]["Garment"],
                "Comfort / 25": item["Breakdown"]["Comfort"],
                "Feel / 15": item["Breakdown"]["Feel"],
                "Total / 100": item["Score"],
            })
        st.dataframe(pd.DataFrame(table), use_container_width=True, hide_index=True)

    with st.expander(f"View {best['Fabric']} fabric details"):
        data = FABRICS[best["Fabric"]]
        st.write(data["description"])
        st.write(f"**Construction:** {data['construction']}")
        st.write("**Main properties:**")
        for prop in data["properties"]:
            st.markdown(f"- {prop}")
        st.write("**Common end-uses:** " + ", ".join(data["uses"]))

    st.caption("Scores are educational estimates based on the selected preferences. Actual fabric performance depends on fibre, yarn, GSM, construction and finishing.")
else:
    st.info("Select all four options and press **Recommend Fabric** to see your result.")

st.markdown("---")
st.caption("Fabric Finder · Mahreen Nawaz · 25TE028")
