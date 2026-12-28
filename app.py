
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import re

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Netflix Content Intelligence",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. PREMIUM NETFLIX INTELLIGENCE CSS
# ==========================================

st.markdown("""
<style>

/* ==========================================
   GLOBAL DESIGN SYSTEM
========================================== */

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');

:root {
    --background: #0B0B0F;
    --surface: #15151C;
    --surface-light: #1C1C25;
    --border: #2B2B36;
    --netflix-red: #E50914;
    --text-primary: #F5F5F7;
    --text-secondary: #A0A0AD;
    --text-muted: #70707D;
}

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background:
        radial-gradient(
            ellipse at 85% 0%,
            rgba(229, 9, 20, 0.07),
            transparent 35%
        ),
        #0B0B0F;

    color: var(--text-primary);
}

/* Main layout */

.block-container {
    max-width: 1500px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    padding-left: 2.5rem;
    padding-right: 2.5rem;
}


/* ==========================================
   SIDEBAR DESIGN
========================================== */

[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #14141B 0%,
        #101015 100%
    );

    border-right: 1px solid #292932;
}

[data-testid="stSidebar"] > div:first-child {
    padding: 1.8rem 1.2rem;
}

/* Sidebar headings */

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF;
    font-weight: 800;
    letter-spacing: -0.5px;
}

/* Sidebar text */

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #B8B8C4;
}

/* Sidebar separators */

[data-testid="stSidebar"] hr {
    border-color: #30303A;
    margin-top: 1.3rem;
    margin-bottom: 1.3rem;
}

/* Sidebar inputs */

[data-testid="stSidebar"] div[data-baseweb="select"] > div {
    background-color: #202029;
    border: 1px solid #353540;
    border-radius: 9px;
}

[data-testid="stSidebar"] input {
    background-color: #202029;
    color: white;
    border-radius: 8px;
}

/* Sidebar captions */

[data-testid="stSidebar"] .stCaption {
    color: #858591;
    font-size: 0.76rem;
}


/* ==========================================
   PREMIUM GLASSMORPHISM EFFECT
========================================== */

/* Glass KPI Cards */
div[data-testid="stMetric"] {
    background: rgba(35, 35, 46, 0.48) !important;
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 20px !important;
    box-shadow:
        0 8px 32px rgba(0, 0, 0, 0.28),
        inset 0 1px 0 rgba(255, 255, 255, 0.08);
    transition: all 0.35s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-6px);
    background: rgba(55, 35, 48, 0.62) !important;
    border-color: rgba(229, 9, 20, 0.55) !important;
    box-shadow:
        0 15px 38px rgba(0, 0, 0, 0.35),
        0 0 20px rgba(229, 9, 20, 0.12);
}

/* Glass Insight Cards */
.insight {
    background: rgba(30, 30, 42, 0.48) !important;
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.11) !important;
    border-radius: 18px !important;
    box-shadow:
        0 8px 28px rgba(0, 0, 0, 0.25),
        inset 0 1px 0 rgba(255, 255, 255, 0.06);
    transition: all 0.3s ease;
}

.insight:hover {
    transform: translateY(-4px);
    border-color: rgba(229, 9, 20, 0.45) !important;
}

/* Glass Sidebar */
section[data-testid="stSidebar"] > div {
    background: rgba(18, 18, 27, 0.82) !important;
    backdrop-filter: blur(22px);
    -webkit-backdrop-filter: blur(22px);
    border-right: 1px solid rgba(255, 255, 255, 0.09);
}

/* Glass Input Fields */
.stSelectbox > div > div,
.stMultiSelect > div > div,
.stTextInput > div > div {
    background: rgba(255, 255, 255, 0.045) !important;
    backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.12) !important;
    border-radius: 12px !important;
}

/* Glass Expanders */
div[data-testid="stExpander"] {
    background: rgba(30, 30, 42, 0.42);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(255, 255, 255, 0.10);
    border-radius: 16px;
}

/* Subtle glass glow */
div[data-testid="stMetric"]::after {
    content: "";
    position: absolute;
    top: 0;
    right: 0;
    width: 100px;
    height: 100px;
    background: radial-gradient(
        circle,
        rgba(229, 9, 20, 0.10),
        transparent 70%
    );
    pointer-events: none;
}


/* ==========================================
   PREMIUM CINEMATIC GLASS HERO
========================================== */

.hero {
    position: relative;
    overflow: hidden;
    isolation: isolate;

    /* Glass background */
    background:
        radial-gradient(
            circle at 88% 15%,
            rgba(229, 9, 20, 0.22),
            transparent 38%
        ),
        linear-gradient(
            125deg,
            rgba(45, 25, 32, 0.72),
            rgba(24, 22, 31, 0.68),
            rgba(16, 16, 24, 0.78)
        );

    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);

    /* Layout */
    padding: 58px 52px;
    border-radius: 24px;
    margin-bottom: 38px;

    /* Glass border and depth */
    border: 1px solid rgba(255, 255, 255, 0.13);

    box-shadow:
        0 20px 55px rgba(0, 0, 0, 0.32),
        inset 0 1px 0 rgba(255, 255, 255, 0.10),
        0 0 35px rgba(229, 9, 20, 0.055);

    transition: all 0.35s ease;
}

/* Ambient red glow */
.hero::before {
    content: "";
    position: absolute;
    top: -120px;
    right: -80px;

    width: 350px;
    height: 350px;

    background: radial-gradient(
        circle,
        rgba(229, 9, 20, 0.20),
        transparent 70%
    );

    filter: blur(20px);
    z-index: -1;
    pointer-events: none;
}

/* Decorative glass highlight */
.hero::after {
    content: "";
    position: absolute;
    top: 0;
    left: 8%;

    width: 45%;
    height: 1px;

    background: linear-gradient(
        90deg,
        transparent,
        rgba(255, 255, 255, 0.35),
        transparent
    );

    pointer-events: none;
}

/* Hero heading */
.hero h1 {
    color: #FFFFFF;
    font-size: clamp(32px, 4.2vw, 52px);
    font-weight: 900;
    letter-spacing: -2.2px;
    line-height: 1.12;

    margin-bottom: 17px;

    text-shadow:
        0 4px 20px rgba(0, 0, 0, 0.28);
}

/* Hero description */
.hero p {
    color: #B9B9C6;
    font-size: 14px;
    font-weight: 400;
    letter-spacing: 0.65px;
    line-height: 1.9;

    max-width: 720px;
}

/* Netflix red accent */
.accent {
    color: #FF3344;
    text-shadow:
        0 0 22px rgba(229, 9, 20, 0.24);
}

/* Hover interaction */
.hero:hover {
    border-color: rgba(229, 9, 20, 0.32);

    box-shadow:
        0 24px 65px rgba(0, 0, 0, 0.38),
        inset 0 1px 0 rgba(255, 255, 255, 0.13),
        0 0 40px rgba(229, 9, 20, 0.09);
}

/* Responsive layout */
@media (max-width: 768px) {
    .hero {
        padding: 38px 25px;
        border-radius: 18px;
    }

    .hero h1 {
        font-size: 32px;
        letter-spacing: -1.4px;
    }

    .hero p {
        font-size: 13px;
    }
}

/* ==========================================
   SECTION HEADINGS
========================================== */

.section-title {
    font-size: 23px;
    font-weight: 800;
    color: #FFFFFF;

    margin-top: 38px;
    margin-bottom: 20px;

    letter-spacing: -0.7px;

    border-left: 3px solid #E50914;
    padding-left: 13px;
}


/* ==========================================
   KPI METRIC CARDS
========================================== */

div[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #202029,
        #15151C
    );

    border: 1px solid #30303A;
    border-radius: 16px;

    padding: 23px 21px;

    min-height: 125px;

    box-shadow:
        0 8px 24px rgba(0,0,0,0.20);

    transition: all 0.25s ease;
}

div[data-testid="stMetric"]:hover {
    border-color: rgba(229, 9, 20, 0.7);

    transform: translateY(-4px);

    box-shadow:
        0 12px 28px rgba(229, 9, 20, 0.09);
}

div[data-testid="stMetricLabel"] {
    color: #A6A6B2;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.8px;
}

div[data-testid="stMetricValue"] {
    color: #FFFFFF;
    font-size: clamp(24px, 2.5vw, 34px);
    font-weight: 800;
}

div[data-testid="stMetricDelta"] {
    font-size: 12px;
}


/* ==========================================
   CHART CONTAINERS
========================================== */

div[data-testid="stPlotlyChart"] {
    background: linear-gradient(
        145deg,
        #191920,
        #14141A
    );

    border: 1px solid #2D2D37;
    border-radius: 16px;

    padding: 12px;

    margin-bottom: 20px;

    box-shadow:
        0 8px 25px rgba(0,0,0,0.15);

    transition: border-color 0.25s ease;
}

div[data-testid="stPlotlyChart"]:hover {
    border-color: #454550;
}


/* ==========================================
   ANALYTICAL INSIGHT CARDS
========================================== */

.insight {
    background: linear-gradient(
        115deg,
        #21161A,
        #18181F
    );

    border: 1px solid #40272D;
    border-left: 4px solid #E50914;

    border-radius: 12px;

    padding: 20px 22px;

    margin-bottom: 16px;

    color: #E8E8ED;

    line-height: 1.8;

    box-shadow:
        0 6px 18px rgba(0,0,0,0.15);

    transition: all 0.25s ease;
}

.insight:hover {
    transform: translateX(4px);
    border-color: #77313A;
}


/* ==========================================
   INPUT FIELDS
========================================== */

.stSelectbox label,
.stSlider label,
.stTextInput label,
.stMultiSelect label {
    color: #E5E5EB !important;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: 0.5px;
}

.stSelectbox div[data-baseweb="select"] > div,
.stTextInput input,
.stMultiSelect div[data-baseweb="select"] > div {
    background-color: #202029;
    border: 1px solid #383843;
    border-radius: 9px;
    color: #FFFFFF;
}

.stTextInput input:focus {
    border-color: #E50914;
    box-shadow: 0 0 0 1px #E50914;
}


/* ==========================================
   BUTTONS
========================================== */

.stButton button,
.stDownloadButton button {
    background: linear-gradient(
        110deg,
        #E50914,
        #A80710
    );

    color: #FFFFFF;

    border: 1px solid transparent;
    border-radius: 9px;

    padding: 10px 19px;

    font-weight: 700;

    transition: all 0.25s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #FF2632;
    color: #FFFFFF;

    border-color: #FF2632;

    transform: translateY(-2px);

    box-shadow:
        0 7px 18px rgba(229, 9, 20, 0.2);
}


/* ==========================================
   DATA TABLES
========================================== */

div[data-testid="stDataFrame"],
div[data-testid="stTable"] {
    border: 1px solid #30303A;
    border-radius: 13px;
    overflow: hidden;
    background: #15151B;
}


/* ==========================================
   EXPANDERS
========================================== */

[data-testid="stExpander"] {
    background: #17171E;
    border: 1px solid #30303A;
    border-radius: 12px;
}

[data-testid="stExpander"] summary {
    color: #FFFFFF;
    font-weight: 600;
}


/* ==========================================
   DIVIDERS
========================================== */

hr {
    border-color: #2B2B34;
}


/* ==========================================
   FOOTER
========================================== */

.footer {
    text-align: center;

    padding: 35px 15px;
    margin-top: 45px;

    border-top: 1px solid #292930;

    color: #9999A5;

    letter-spacing: 0.8px;
    line-height: 1.8;
}


/* ==========================================
   RESPONSIVE DESIGN
========================================== */

@media screen and (max-width: 900px) {

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }

    .hero {
        padding: 30px 24px;
    }

    .hero h1 {
        font-size: 32px;
        letter-spacing: -1px;
    }

    div[data-testid="stMetric"] {
        padding: 16px;
    }

}

@media screen and (max-width: 600px) {

    .hero {
        padding: 25px 18px;
    }

    .hero h1 {
        font-size: 27px;
    }

    .section-title {
        font-size: 20px;
    }

}


/* ==========================================
   SCROLLBAR
========================================== */

::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: #101015;
}

::-webkit-scrollbar-thumb {
    background: #393943;
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: #E50914;
}

/* HERO TAG SPACING */

.hero-tags {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 27px;
}

.hero-tags span {
    color: #FFFFFF;
    font-size: 10px;
    letter-spacing: 0.8px;
    padding: 8px 11px;
    border-radius: 8px;
    background: rgba(255,255,255,0.06);
    border: 1px solid rgba(255,255,255,0.10);
}





/* ==========================================
   PLOTLY TOOLBAR STYLING
========================================== */

.stPlotlyChart .modebar {
    background: rgba(0, 0, 0, 0.90) !important;
    border: 1px solid #000000 !important;
    border-radius: 8px !important;
    padding: 5px !important;
}

.stPlotlyChart .modebar-btn svg {
    fill: #FFFFFF !important;
}

.stPlotlyChart .modebar-btn:hover {
    background: rgba(255, 255, 255, 0.12) !important;
}

/* Move toolbar slightly towards the left */

.stPlotlyChart .modebar-container {
    right: 25px !important;
}

/* SIDEBAR SECTION HEADINGS */
.sidebar-heading {
    color: #FFFFFF;
    font-size: 12px;
    font-weight: 750;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    border-left: 3px solid #E50914;
    padding-left: 10px;
    margin: 22px 0 12px;
}

/* PREMIUM SIDEBAR HEADINGS */
.sidebar-heading {
    display: flex;
    align-items: center;
    gap: 10px;
    color: #FFFFFF;
    font-size: 12px;
    font-weight: 750;
    letter-spacing: 1.4px;
    text-transform: uppercase;
    margin: 24px 0 13px;
}

.sidebar-heading span {
    color: #E50914;
    font-size: 11px;
    font-weight: 800;
}

.sidebar-heading::after {
    content: "";
    flex: 1;
    height: 1px;
    background: linear-gradient(
        to right,
        #44444F,
        transparent
    );
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD AND CLEAN DATASET
# ==========================================

@st.cache_data
def load_data():

    df = pd.read_csv(
        "data/netflix_titles.csv",
        encoding="utf-8"
    )

    # Remove duplicate records
    df = df.drop_duplicates(subset="show_id")

    # Handle missing values
    for col in ["director", "cast", "country", "rating"]:
        df[col] = df[col].fillna("Unknown")

    df["date_added"] = pd.to_datetime(
        df["date_added"].astype(str).str.strip(),
        errors="coerce"
    )

    df["release_year"] = pd.to_numeric(
        df["release_year"],
        errors="coerce"
    )

    df["type"] = df["type"].fillna("Unknown")
    df["listed_in"] = df["listed_in"].fillna("Unknown")
    df["duration"] = df["duration"].fillna("Unknown")

    # Extract duration
    df["duration_value"] = pd.to_numeric(
        df["duration"].str.extract(r"(\d+)")[0],
        errors="coerce"
    )

    df["duration_unit"] = df["duration"].str.extract(
        r"([A-Za-z]+)"
    )[0].fillna("Unknown")

    # Extract date information
    df["added_year"] = df["date_added"].dt.year
    df["added_month"] = df["date_added"].dt.month

    return df


try:
    df = load_data()

except FileNotFoundError:
    st.error(
        "Dataset not found! Place netflix_titles.csv "
        "inside the data folder."
    )
    st.stop()

except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.stop()







# ==========================================
# 4. PREMIUM SIDEBAR AND FILTERS
# ==========================================

# BRANDING
st.sidebar.markdown("# :red[ N ] NETFLIX")
st.sidebar.markdown("## Content Intelligence")
st.sidebar.caption("DATA ANALYTICS PLATFORM")
st.sidebar.markdown(":red[●] LIVE DASHBOARD")

st.sidebar.divider()

st.sidebar.caption(
    "Refine your dataset using the filters below."
)


# 01 / CONTENT TYPE
st.sidebar.markdown(
    '<div class="sidebar-heading"><span>01 /</span> CONTENT TYPE</div>',
    unsafe_allow_html=True
)

content_types = ["All"] + sorted(
    df["type"].dropna().unique().tolist()
)

selected_type = st.sidebar.selectbox(
    "Select Content Type",
    content_types,
    help="Choose Movies, TV Shows, or all content."
)


# 02 / RELEASE PERIOD
st.sidebar.markdown(
    '<div class="sidebar-heading"><span>02 /</span> RELEASE PERIOD</div>',
    unsafe_allow_html=True
)

valid_years = df["release_year"].dropna()

min_year = int(valid_years.min())
max_year = int(valid_years.max())

selected_years = st.sidebar.slider(
    "Select Release Year",
    min_value=min_year,
    max_value=max_year,
    value=(min_year, max_year)
)


# 03 / COUNTRY SELECTION
st.sidebar.markdown(
    '<div class="sidebar-heading"><span>03 /</span> COUNTRY SELECTION</div>',
    unsafe_allow_html=True
)

country_options = sorted(
    set(
        country.strip()
        for values in df["country"].dropna()
        for country in str(values).split(",")
        if country.strip() != "Unknown"
        and country.strip()
    )
)

selected_country = st.sidebar.selectbox(
    "Select Country",
    ["All Countries"] + country_options,
    help="Filter titles by their listed country."
)


# SIDEBAR PROJECT FOOTER
st.sidebar.divider()

st.sidebar.markdown(
    "### :red[NETFLIX] CONTENT INTELLIGENCE"
)

st.sidebar.caption(
    "TRANSFORMING STREAMING DATA INTO INSIGHTS"
)

st.sidebar.markdown(
    "**Crafted with** Python · Pandas · Plotly · Streamlit"
)

st.sidebar.caption(
    "DATA • DISCOVERY • DECISIONS"
)




# ==========================================
# 5. APPLY FILTERS
# ==========================================

filtered_df = df.copy()

if selected_type != "All":

    filtered_df = filtered_df[
        filtered_df["type"] == selected_type
    ]

filtered_df = filtered_df[
    filtered_df["release_year"].between(
        selected_years[0],
        selected_years[1]
    )
]

if selected_country != "All Countries":

    filtered_df = filtered_df[
        filtered_df["country"].str.contains(
            re.escape(selected_country),
            case=False,
            na=False
        )
    ]







# ==========================================
# 6. PREMIUM DASHBOARD HERO
# ==========================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-label">
             CONTENT ANALYTICS PLATFORM
        </div>
        <h1>
            NETFLIX <span class="accent">INSIGHTS.</span>
        </h1>
        <p>
            Discover the stories behind the screen.
            Explore Netflix's global catalogue through
            interactive visualizations, content trends
            and data-driven insights.
        </p>
        <div class="hero-tags">
            <span>◈ MOVIES & TV SHOWS</span>
            <span>◈ GLOBAL TRENDS</span>
            <span>◈ DATA-DRIVEN INSIGHTS</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

st.caption(f"ANALYSING {len(filtered_df):,} TITLES")




# ==========================================
# 7. ADVANCED KPI CARDS
# ==========================================

total_titles = len(filtered_df)

total_movies = (
    filtered_df["type"] == "Movie"
).sum()

total_shows = (
    filtered_df["type"] == "TV Show"
).sum()

unique_directors = (
    filtered_df.loc[
        filtered_df["director"] != "Unknown",
        "director"
    ].nunique()
)

# Calculate content percentages safely
movie_percentage = (
    total_movies / total_titles * 100
    if total_titles > 0 else 0
)

show_percentage = (
    total_shows / total_titles * 100
    if total_titles > 0 else 0
)

# Display KPI cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        label="TOTAL TITLES",
        value=f"{total_titles:,}",
        delta="Filtered catalogue",
        delta_color="off"
    )

with col2:
    st.metric(
        label="MOVIES",
        value=f"{total_movies:,}",
        delta=f"{movie_percentage:.1f}% of catalogue",
        delta_color="off"
    )

with col3:
    st.metric(
        label="TV SHOWS",
        value=f"{total_shows:,}",
        delta=f"{show_percentage:.1f}% of catalogue",
        delta_color="off"
    )

with col4:
    st.metric(
        label="KNOWN DIRECTORS",
        value=f"{unique_directors:,}",
        delta="Unique directors",
        delta_color="off"
    )



# ==========================================
# 8. CONTENT DISTRIBUTION
# ==========================================

st.markdown(
    '<div class="section-title">01 / Content Distribution</div>',
    unsafe_allow_html=True
)

col1, col2 = st.columns(2)

# ------------------------------------------
# MOVIES VS TV SHOWS
# ------------------------------------------

with col1:

    type_counts = (
        filtered_df["type"]
        .value_counts()
        .rename_axis("Content Type")
        .reset_index(name="Count")
    )

    total_titles = type_counts["Count"].sum()

    fig_type = px.pie(
        type_counts,
        names="Content Type",
        values="Count",
        hole=0.65,
        color="Content Type",
        color_discrete_map={
            "Movie": "#E50914",
            "TV Show": "#85858F"
        },
        title="Movies vs TV Shows"
    )

    fig_type.update_traces(
        textposition="outside",
        textinfo="label+percent",
        textfont=dict(
            size=14,
            color="white",
            family="Inter"
        ),
        automargin=True,
        marker=dict(
            line=dict(
                color="#15151B",
                width=3
            )
        ),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Titles: %{value:,}<br>"
            "Share: %{percent}"
            "<extra></extra>"
        ),
        sort=False
    )

    fig_type.add_annotation(
        text=(
            f"<b>{total_titles:,}</b>"
            "<br><span style='font-size:10px;color:#9999A5'>"
            "TOTAL TITLES</span>"
        ),
        x=0.5,
        y=0.5,
        showarrow=False,
        font=dict(
            size=23,
            color="white",
            family="Inter"
        )
    )

    fig_type.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=430,
        autosize=True,
        margin=dict(l=35, r=35, t=75, b=75),
        title=dict(
            font=dict(size=18, color="white"),
            x=0.05
        ),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=-0.17,
            xanchor="center",
            x=0.5,
            font=dict(size=12, color="white")
        )
    )

    st.plotly_chart(
        fig_type,
        use_container_width=True,
        config={
            "responsive": True,
            "displayModeBar": True,
            "displaylogo": False,
            "toImageButtonOptions": {
                "format": "png",
                "filename": "netflix_content_distribution",
                "height": 900,
                "width": 1600,
                "scale": 2
            }
        }
    )


# ------------------------------------------
# TOP 10 CONTENT RATINGS
# ------------------------------------------

with col2:

    rating_counts = (
        filtered_df["rating"]
        .value_counts()
        .head(10)
        .reset_index()
    )

    rating_counts.columns = ["Rating", "Count"]

    fig_rating = px.bar(
        rating_counts,
        x="Rating",
        y="Count",
        color="Count",
        color_continuous_scale=[
            "#650000",
            "#E50914"
        ],
        title="Top 10 Content Ratings",
        text="Count"
    )

    fig_rating.update_traces(
        textposition="outside",
        textfont=dict(
            color="white",
            size=11
        ),
        marker_line_width=0,
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Titles: %{y:,}"
            "<extra></extra>"
        )
    )

    fig_rating.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=430,
        autosize=True,
        margin=dict(l=35, r=20, t=75, b=65),
        title=dict(
            font=dict(size=18, color="white"),
            x=0.05
        ),
        coloraxis_showscale=False,
        showlegend=False,
        xaxis=dict(
            title="CONTENT RATING",
            showgrid=False,
            tickfont=dict(size=11)
        ),
        yaxis=dict(
            title="NUMBER OF TITLES",
            showgrid=True,
            gridcolor="rgba(255,255,255,0.07)"
        )
    )

    st.plotly_chart(
        fig_rating,
        use_container_width=True,
        config={
            "responsive": True,
            "displayModeBar": True,
            "displaylogo": False,
            "toImageButtonOptions": {
                "format": "png",
                "filename": "netflix_content_ratings",
                "height": 900,
                "width": 1600,
                "scale": 2
            }
        }
    )





# ==========================================
# 9. RELEASE YEAR ANALYSIS
# ==========================================

st.markdown(
    '<div class="section-title">03 / Release Year Analysis</div>',
    unsafe_allow_html=True
)

year_data = (
    filtered_df.groupby(["release_year", "type"])
    .size()
    .reset_index(name="Count")
)

# STACKED AREA CHART
fig_year = px.area(
    year_data,
    x="release_year",
    y="Count",
    color="type",
    markers=True,
    color_discrete_map={
        "Movie": "#E50914",
        "TV Show": "#85858F"
    },
    category_orders={
        "type": ["Movie", "TV Show"]
    },
    labels={
        "release_year": "Release Year",
        "Count": "Number of Titles",
        "type": "Content Type"
    },
    title="Netflix Content Distribution by Release Year"
)

# PREMIUM CHART STYLING
fig_year.update_traces(
    line=dict(width=2),
    marker=dict(size=5),
    hovertemplate=(
        "<b>%{fullData.name}</b><br>"
        "Release Year: %{x}<br>"
        "Titles: %{y:,}"
        "<extra></extra>"
    )
)

fig_year.update_layout(
    barmode="stack",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        family="Inter",
        color="white"
    ),
    title=dict(
        text="Netflix Content Distribution by Release Year",
        font=dict(size=20, color="white"),
        x=0.02,
        y=0.96
    ),
    xaxis=dict(
        title="RELEASE YEAR",
        dtick=5,
        showgrid=False,
        zeroline=False
    ),
    yaxis=dict(
        title="NUMBER OF TITLES",
        showgrid=True,
        gridcolor="rgba(255,255,255,0.08)",
        zeroline=False
    ),
    legend=dict(
        title=dict(text=""),
        orientation="v",
        x=1,
        xanchor="right",
        y=1.22,
        yanchor="top",
        font=dict(
            size=13,
            color="white",
            family="Inter"
        ),
        bgcolor="rgba(32,32,39,0.75)",
        bordercolor="#44444F",
        borderwidth=1,
        itemsizing="constant"
    ),
    margin=dict(
        l=50,
        r=25,
        t=125,
        b=60
    ),
    height=480,
    hoverlabel=dict(
        bgcolor="#191920",
        bordercolor="#E50914",
        font=dict(
            color="white",
            family="Inter"
        )
    )
)

# DISPLAY CHART
st.plotly_chart(
    fig_year,
    use_container_width=True,
    config={
        "responsive": True,
        "displayModeBar": True,
        "displaylogo": False,
        "scrollZoom": True,
        "toImageButtonOptions": {
            "format": "png",
            "filename": "netflix_release_trends",
            "height": 900,
            "width": 1600,
            "scale": 2
        }
    }
)




# ==========================================
# 10. ADVANCED COUNTRY ANALYSIS
# ==========================================

st.markdown(
    '<div class="section-title">03 / Global Content Production</div>',
    unsafe_allow_html=True
)

# PREPARE COUNTRY DATA

country_data = filtered_df[
    filtered_df["country"] != "Unknown"
][["show_id", "type", "country"]].copy()

country_data["country"] = country_data["country"].str.split(",")

country_data = country_data.explode("country")

country_data["country"] = country_data["country"].str.strip()

country_data = country_data[country_data["country"] != ""]

# FIND TOP 10 COUNTRIES

top_country_names = (
    country_data.groupby("country")["show_id"]
    .nunique()
    .nlargest(10)
    .index
)

country_chart_data = country_data[
    country_data["country"].isin(top_country_names)
]

country_chart_data = (
    country_chart_data.groupby(["country", "type"])
    ["show_id"].nunique()
    .reset_index(name="Titles")
)

# CREATE COUNTRY CHART

if not country_chart_data.empty:

    fig_country = px.bar(
        country_chart_data,
        x="country",
        y="Titles",
        color="type",
        barmode="group",
        color_discrete_map={
            "Movie": "#E50914",
            "TV Show": "#888888"
        },
        title="Top 10 Countries: Movies vs TV Shows"
    )

    fig_country.update_traces(
        marker_line_width=0,
        hovertemplate=(
            "<b>%{x}</b><br>"
            "Content Type: %{fullData.name}<br>"
            "Number of Titles: %{y:,}"
            "<extra></extra>"
        )
    )

    fig_country.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",

        height=500,
        autosize=True,

        margin=dict(
            l=55,
            r=30,
            t=115,
            b=110
        ),

        title=dict(
            font=dict(
                size=19,
                color="white",
                family="Inter"
            ),
            x=0.03,
            y=0.96
        ),

        xaxis=dict(
            title="COUNTRY",
            showgrid=False,
            tickangle=-35,
            tickfont=dict(
                size=11,
                color="white"
            )
        ),

        yaxis=dict(
            title="NUMBER OF TITLES",
            showgrid=True,
            gridcolor="rgba(255,255,255,0.07)",
            zeroline=False
        ),

        # MOVIE / TV SHOW LEGEND

        legend=dict(
            title=dict(text=""),
            orientation="v",
            x=1,
            xanchor="right",
            y=1.22,
            yanchor="top",
            font=dict(
                size=13,
                color="white",
                family="Inter"
            ),
            bgcolor="rgba(32,32,39,0.75)",
            bordercolor="#44444F",
            borderwidth=1,
            itemsizing="constant"
        ),

        hoverlabel=dict(
            bgcolor="#202027",
            bordercolor="#E50914",
            font=dict(
                color="white",
                size=12
            )
        ),

        bargap=0.25,
        bargroupgap=0.12
    )

    # DISPLAY CHART

    st.plotly_chart(
        fig_country,
        use_container_width=True,
        config={
            "responsive": True,
            "displayModeBar": True,
            "displaylogo": False,
            "toImageButtonOptions": {
                "format": "png",
                "filename": "netflix_country_analysis",
                "height": 900,
                "width": 1600,
                "scale": 2
            }
        }
    )

else:

    st.info("No country information available.")


# PREPARE TOP COUNTRIES FOR KEY INSIGHTS

top_countries = (
    country_data.groupby("country")["show_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

top_countries.columns = ["Country", "Total Titles"]




# ==========================================
# 11. ADVANCED GENRE ANALYSIS
# ==========================================

st.markdown(
    '<div class="section-title">04 / Genre Intelligence</div>',
    unsafe_allow_html=True
)

genre_data = filtered_df[
    filtered_df["listed_in"] != "Unknown"
][["show_id", "type", "listed_in"]].copy()

genre_data["genre"] = genre_data["listed_in"].str.split(",")

genre_data = genre_data.explode("genre")

genre_data["genre"] = genre_data["genre"].str.strip()

genre_data = genre_data[genre_data["genre"] != ""]

# Identify top 10 genres
top_genre_names = (
    genre_data.groupby("genre")["show_id"]
    .nunique()
    .nlargest(10)
    .index
)

genre_chart_data = genre_data[
    genre_data["genre"].isin(top_genre_names)
]

genre_chart_data = (
    genre_chart_data.groupby(["genre", "type"])
    ["show_id"].nunique()
    .reset_index(name="Titles")
)

if not genre_chart_data.empty:

    fig_genre = px.bar(
        genre_chart_data,
        x="Titles",
        y="genre",
        color="type",
        orientation="h",
        barmode="group",
        color_discrete_map={
            "Movie": "#E50914",
            "TV Show": "#888888"
        },
        title="Top 10 Genres by Content Type",
        hover_data={
            "genre": True,
            "type": True,
            "Titles": True
        }
    )

    fig_genre.update_traces(
        texttemplate="%{x:,}",
        textposition="outside",
        textfont=dict(
            color="white",
            size=11,
            family="Inter"
        ),
        cliponaxis=False,
        marker_line_width=0,
        hovertemplate=(
            "<b>%{y}</b><br>"
            "Content Type: %{fullData.name}<br>"
            "Titles: %{x:,}"
            "<extra></extra>"
        )
    )

    fig_genre.update_layout(
        template="plotly_dark",

        paper_bgcolor="#15151B",
        plot_bgcolor="#15151B",

        title=dict(
            text="Top 10 Genres by Content Type",
            font=dict(
                size=20,
                color="white",
                family="Inter"
            ),
            x=0.02,
            y=0.96
        ),

        font=dict(
            family="Inter",
            color="white",
            size=12
        ),

        xaxis=dict(
            title="NUMBER OF TITLES",
            title_font=dict(size=11, color="#AAAAAA"),
            tickfont=dict(size=11, color="#CCCCCC"),
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        ),

        yaxis=dict(
            title="",
            tickfont=dict(size=12, color="#E5E5E5"),
            categoryorder="total ascending",
            showgrid=False
        ),

        # Movie / TV Show legend
        legend=dict(
            title=dict(text=""),
            orientation="v",
            x=0.98,
            xanchor="right",
            y=1.12,
            yanchor="top",
            font=dict(
                size=14,
                color="white",
                family="Inter"
            ),
            bgcolor="rgba(32,32,39,0.90)",
            bordercolor="#55555F",
            borderwidth=1,
            itemsizing="constant"
        ),

        bargap=0.28,
        bargroupgap=0.12,

        margin=dict(
            l=145,
            r=45,
            t=150,
            b=65
        ),

        height=600,

        hoverlabel=dict(
            bgcolor="#202027",
            bordercolor="#E50914",
            font=dict(
                family="Inter",
                size=12,
                color="white"
            )
        )
    )

    st.plotly_chart(
        fig_genre,
        use_container_width=True,
        config={
            "responsive": True,
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True,
            "modeBarButtonsToRemove": [],
            "toImageButtonOptions": {
                "format": "png",
                "filename": "netflix_genre_analysis",
                "height": 900,
                "width": 1600,
                "scale": 2
            }
        }
    )

else:
    st.info("No genre information available.")

# ==========================================
# PREPARE TOP GENRES FOR KEY ANALYTICAL INSIGHTS
# ==========================================

genre_data = filtered_df[
    filtered_df["listed_in"] != "Unknown"
][["show_id", "listed_in"]].copy()

genre_data["genre"] = genre_data["listed_in"].str.split(",")

genre_data = genre_data.explode("genre")

genre_data["genre"] = genre_data["genre"].str.strip()

top_genres = (
    genre_data.groupby("genre")["show_id"]
    .nunique()
    .sort_values(ascending=False)
    .head(10)
    .reset_index()
)

top_genres.columns = ["Genre", "Total Titles"]



# ==========================================
# 12. CONTENT ADDITION TRENDS
# ==========================================

st.markdown(
    '<div class="section-title">05 / Content Additions</div>',
    unsafe_allow_html=True
)

added_data = (
    filtered_df.dropna(subset=["added_year"])
    .groupby("added_year")
    .size()
    .reset_index(name="Count")
    .sort_values("added_year")
)

if not added_data.empty:

    fig_added = px.area(
        added_data,
        x="added_year",
        y="Count",
        markers=True,
        title="Titles Added to Netflix by Year",
        color_discrete_sequence=["#E50914"]
    )

    # Area chart styling
    fig_added.update_traces(
        line=dict(
            color="#E50914",
            width=3
        ),
        fill="tozeroy",
        fillcolor="rgba(229, 9, 20, 0.20)",
        marker=dict(
            size=8,
            color="#E50914",
            line=dict(
                color="#FFFFFF",
                width=1.5
            )
        ),
        hovertemplate=(
            "<b>Year: %{x}</b><br>"
            "Titles Added: %{y:,}"
            "<extra></extra>"
        )
    )

    fig_added.update_layout(
        template="plotly_dark",

        paper_bgcolor="#15151B",
        plot_bgcolor="#15151B",

        title=dict(
            text="Titles Added to Netflix by Year",
            font=dict(
                size=20,
                color="white",
                family="Inter"
            ),
            x=0.02,
            y=0.95
        ),

        font=dict(
            family="Inter",
            color="white",
            size=12
        ),

        xaxis=dict(
            title="YEAR ADDED",
            title_font=dict(
                size=11,
                color="#AAAAAA"
            ),
            tickfont=dict(
                size=11,
                color="#CCCCCC"
            ),
            showgrid=False,
            zeroline=False,
            dtick=1
        ),

        yaxis=dict(
            title="NUMBER OF TITLES",
            title_font=dict(
                size=11,
                color="#AAAAAA"
            ),
            tickfont=dict(
                size=11,
                color="#CCCCCC"
            ),
            showgrid=True,
            gridcolor="rgba(255,255,255,0.08)",
            zeroline=False
        ),

        margin=dict(
            l=65,
            r=35,
            t=100,
            b=65
        ),

        height=480,

        hoverlabel=dict(
            bgcolor="#202027",
            bordercolor="#E50914",
            font=dict(
                family="Inter",
                size=12,
                color="white"
            )
        )
    )

    st.plotly_chart(
        fig_added,
        use_container_width=True,
        config={
            "responsive": True,
            "displayModeBar": True,
            "displaylogo": False,
            "scrollZoom": True,
            "toImageButtonOptions": {
                "format": "png",
                "filename": "netflix_content_additions",
                "height": 900,
                "width": 1600,
                "scale": 2
            }
        }
    )

else:
    st.info("No addition date information available.")




# ==========================================
# 13. DURATION ANALYSIS
# ==========================================

st.markdown(
    '<div class="section-title">06 / Duration Analysis</div>',
    unsafe_allow_html=True
)

movie_data = filtered_df[
    (filtered_df["type"] == "Movie") &
    (filtered_df["duration_unit"].str.lower() == "min")
]

show_data = filtered_df[
    (filtered_df["type"] == "TV Show") &
    (filtered_df["duration_unit"].str.lower().str.startswith("season"))
]

col1, col2 = st.columns(2)

# ==========================================
# MOVIE DURATION DISTRIBUTION
# ==========================================

with col1:

    if not movie_data.empty:

        fig_movie = px.histogram(
            movie_data,
            x="duration_value",
            nbins=25,
            color_discrete_sequence=["#E50914"],
            title="Movie Duration Distribution"
        )

        fig_movie.update_traces(
            marker=dict(
                line=dict(
                    color="#15151B",
                    width=1
                )
            ),
            hovertemplate=(
                "Duration: %{x} minutes<br>"
                "Number of Movies: %{y:,}"
                "<extra></extra>"
            )
        )

        fig_movie.update_layout(
            template="plotly_dark",

            paper_bgcolor="#15151B",
            plot_bgcolor="#15151B",

            title=dict(
                text="Movie Duration Distribution",
                font=dict(
                    size=17,
                    color="white",
                    family="Inter"
                ),
                x=0.03
            ),

            font=dict(
                family="Inter",
                color="white",
                size=11
            ),

            xaxis=dict(
                title="DURATION (MINUTES)",
                title_font=dict(size=10, color="#AAAAAA"),
                tickfont=dict(size=10, color="#CCCCCC"),
                showgrid=False,
                zeroline=False
            ),

            yaxis=dict(
                title="NUMBER OF MOVIES",
                title_font=dict(size=10, color="#AAAAAA"),
                tickfont=dict(size=10, color="#CCCCCC"),
                showgrid=True,
                gridcolor="rgba(255,255,255,0.08)",
                zeroline=False
            ),

            margin=dict(
                l=60,
                r=20,
                t=85,
                b=65
            ),

            height=460,

            hoverlabel=dict(
                bgcolor="#202027",
                bordercolor="#E50914",
                font=dict(
                    family="Inter",
                    size=11,
                    color="white"
                )
            )
        )

        st.plotly_chart(
            fig_movie,
            use_container_width=True,
            config={
                "responsive": True,
                "displayModeBar": True,
                "displaylogo": False,
                "scrollZoom": True,
                "toImageButtonOptions": {
                    "format": "png",
                    "filename": "netflix_movie_duration",
                    "height": 900,
                    "width": 1600,
                    "scale": 2
                }
            }
        )

    else:
        st.info("No movie duration data available.")


# ==========================================
# TV SHOW SEASONS DISTRIBUTION
# ==========================================

with col2:

    if not show_data.empty:

        season_counts = (
            show_data["duration_value"]
            .value_counts()
            .sort_index()
            .reset_index()
        )

        season_counts.columns = ["Seasons", "Shows"]

        fig_seasons = px.bar(
            season_counts,
            x="Seasons",
            y="Shows",
            color="Shows",
            color_continuous_scale=[
                "#650000",
                "#E50914"
            ],
            text="Shows",
            title="TV Show Seasons Distribution"
        )

        fig_seasons.update_traces(
            texttemplate="%{text:,}",
            textposition="outside",
            textfont=dict(
                color="white",
                size=11,
                family="Inter"
            ),
            cliponaxis=False,
            marker_line_width=0,
            hovertemplate=(
                "Seasons: %{x}<br>"
                "Number of TV Shows: %{y:,}"
                "<extra></extra>"
            )
        )

        fig_seasons.update_layout(
            template="plotly_dark",

            paper_bgcolor="#15151B",
            plot_bgcolor="#15151B",

            title=dict(
                text="TV Show Seasons Distribution",
                font=dict(
                    size=17,
                    color="white",
                    family="Inter"
                ),
                x=0.03
            ),

            font=dict(
                family="Inter",
                color="white",
                size=11
            ),

            xaxis=dict(
                title="NUMBER OF SEASONS",
                title_font=dict(size=10, color="#AAAAAA"),
                tickfont=dict(size=10, color="#CCCCCC"),
                dtick=1,
                showgrid=False,
                zeroline=False
            ),

            yaxis=dict(
                title="NUMBER OF TV SHOWS",
                title_font=dict(size=10, color="#AAAAAA"),
                tickfont=dict(size=10, color="#CCCCCC"),
                showgrid=True,
                gridcolor="rgba(255,255,255,0.08)",
                zeroline=False
            ),

            coloraxis_showscale=False,

            margin=dict(
                l=60,
                r=25,
                t=85,
                b=65
            ),

            height=460,

            hoverlabel=dict(
                bgcolor="#202027",
                bordercolor="#E50914",
                font=dict(
                    family="Inter",
                    size=11,
                    color="white"
                )
            )
        )

        st.plotly_chart(
            fig_seasons,
            use_container_width=True,
            config={
                "responsive": True,
                "displayModeBar": True,
                "displaylogo": False,
                "scrollZoom": True,
                "toImageButtonOptions": {
                    "format": "png",
                    "filename": "netflix_tv_seasons",
                    "height": 900,
                    "width": 1600,
                    "scale": 2
                }
            }
        )

    else:
        st.info("No TV show season data available.")





# ==========================================
# 14. STATISTICAL ANALYSIS
# ==========================================

st.markdown(
    '<div class="section-title">07 / Statistical Analysis</div>',
    unsafe_allow_html=True
)

# Prepare movie and TV show duration data
movie_stats = filtered_df[
    (filtered_df["type"] == "Movie") &
    (filtered_df["duration_unit"].str.lower() == "min")
]["duration_value"].dropna()

tv_stats = filtered_df[
    (filtered_df["type"] == "TV Show") &
    (filtered_df["duration_unit"].str.lower().str.startswith("season"))
]["duration_value"].dropna()

tab1, tab2, tab3 = st.tabs([
    "Movie Statistics",
    "TV Show Statistics",
    "Catalogue Statistics"
])

# ==========================================
# MOVIE STATISTICS
# ==========================================

with tab1:

    if not movie_stats.empty:

        movie_summary = pd.DataFrame({
            "Metric": [
                "Mean Duration",
                "Median Duration",
                "Minimum Duration",
                "Maximum Duration",
                "Standard Deviation"
            ],
            "Value": [
                round(movie_stats.mean(), 2),
                round(movie_stats.median(), 2),
                round(movie_stats.min(), 2),
                round(movie_stats.max(), 2),
                round(movie_stats.std(), 2)
            ]
        })

        st.dataframe(
            movie_summary,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Average Movie Duration",
            f"{movie_stats.mean():.1f} minutes"
        )

    else:
        st.info("No movie duration data available.")


# ==========================================
# TV SHOW STATISTICS
# ==========================================

with tab2:

    if not tv_stats.empty:

        tv_summary = pd.DataFrame({
            "Metric": [
                "Mean Seasons",
                "Median Seasons",
                "Minimum Seasons",
                "Maximum Seasons",
                "Standard Deviation"
            ],
            "Value": [
                round(tv_stats.mean(), 2),
                round(tv_stats.median(), 2),
                round(tv_stats.min(), 2),
                round(tv_stats.max(), 2),
                round(tv_stats.std(), 2)
            ]
        })

        st.dataframe(
            tv_summary,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Average Number of Seasons",
            f"{tv_stats.mean():.2f}"
        )

    else:
        st.info("No TV show season data available.")


# ==========================================
# CATALOGUE STATISTICS
# ==========================================

with tab3:

    release_stats = filtered_df[
        "release_year"
    ].dropna()

    if not release_stats.empty:

        st.markdown("### Release Year Statistics")

        stat_col1, stat_col2 = st.columns(2)

        with stat_col1:

            st.metric(
                "Mean Release Year",
                f"{release_stats.mean():.1f}"
            )

            st.metric(
                "Oldest Release Year",
                f"{int(release_stats.min())}"
            )

        with stat_col2:

            st.metric(
                "Median Release Year",
                f"{release_stats.median():.1f}"
            )

            st.metric(
                "Latest Release Year",
                f"{int(release_stats.max())}"
            )

        st.metric(
            "Standard Deviation",
            f"{release_stats.std():.2f}"
        )

    else:
        st.info("No release year data available.")


# ==========================================
# 15. CONTENT GROWTH ANALYSIS
# ==========================================

st.markdown(
    '<div class="section-title">08 / Content Growth Analysis</div>',
    unsafe_allow_html=True
)

growth_data = (
    filtered_df.dropna(subset=["added_year"])
    .groupby("added_year")
    .size()
    .reset_index(name="Titles Added")
    .sort_values("added_year")
)

if len(growth_data) >= 2:

    # Find the actual previous calendar year's additions
    year_counts = growth_data.set_index(
        "added_year"
    )["Titles Added"]

    growth_data["Previous Year"] = (
        growth_data["added_year"].apply(
            lambda year: year_counts.get(year - 1, np.nan)
        )
    )

    # Calculate year-over-year growth
    growth_data["Growth Rate (%)"] = (
        (
            growth_data["Titles Added"] -
            growth_data["Previous Year"]
        ) /
        growth_data["Previous Year"].replace(0, np.nan)
    ) * 100

    growth_data["Growth Rate (%)"] = (
        growth_data["Growth Rate (%)"].round(2)
    )

    # Display growth data
    st.markdown("### Annual Content Growth Report")

    st.dataframe(
        growth_data,
        use_container_width=True,
        hide_index=True
    )

    growth_chart_data = growth_data.dropna(
        subset=["Growth Rate (%)"]
    )

    if not growth_chart_data.empty:

        fig_growth = px.bar(
            growth_chart_data,
            x="added_year",
            y="Growth Rate (%)",
            title="Year-over-Year Content Addition Growth",
            color="Growth Rate (%)",
            color_continuous_scale=[
                "#777777",
                "#650000",
                "#E50914"
            ],
            labels={
                "added_year": "Year",
                "Growth Rate (%)": "Growth (%)"
            }
        )

        fig_growth.update_traces(
            marker_line_width=0,
            hovertemplate=(
                "<b>Year: %{x}</b><br>"
                "Growth Rate: %{y:.2f}%"
                "<extra></extra>"
            )
        )

        fig_growth.update_layout(
            template="plotly_dark",

            paper_bgcolor="#15151B",
            plot_bgcolor="#15151B",

            title=dict(
                text="Year-over-Year Content Addition Growth",
                font=dict(
                    size=20,
                    color="white",
                    family="Inter"
                ),
                x=0.02
            ),

            font=dict(
                family="Inter",
                color="white",
                size=12
            ),

            xaxis=dict(
                title="YEAR",
                title_font=dict(size=11, color="#AAAAAA"),
                tickfont=dict(size=11, color="#CCCCCC"),
                dtick=1,
                showgrid=False,
                zeroline=False
            ),

            yaxis=dict(
                title="GROWTH RATE (%)",
                title_font=dict(size=11, color="#AAAAAA"),
                tickfont=dict(size=11, color="#CCCCCC"),
                showgrid=True,
                gridcolor="rgba(255,255,255,0.08)",
                zeroline=True,
                zerolinecolor="#777777"
            ),

            coloraxis_showscale=False,

            margin=dict(
                l=65,
                r=35,
                t=100,
                b=65
            ),

            height=480,

            hoverlabel=dict(
                bgcolor="#202027",
                bordercolor="#E50914",
                font=dict(
                    family="Inter",
                    size=12,
                    color="white"
                )
            )
        )

        st.plotly_chart(
            fig_growth,
            use_container_width=True,
            config={
                "responsive": True,
                "displayModeBar": True,
                "displaylogo": False,
                "scrollZoom": True,
                "toImageButtonOptions": {
                    "format": "png",
                    "filename": "netflix_content_growth",
                    "height": 900,
                    "width": 1600,
                    "scale": 2
                }
            }
        )

    else:
        st.info(
            "No consecutive-year data available "
            "to calculate growth rates."
        )

else:
    st.info("At least two years of addition data are required.")


# ==========================================
# 16. KEY ANALYTICAL INSIGHTS
# ==========================================

st.markdown(
    '<div class="section-title">09 / Key Analytical Insights</div>',
    unsafe_allow_html=True
)

if not filtered_df.empty:

    # Calculate catalogue totals using current filters
    total_titles = len(filtered_df)

    total_movies = (
        filtered_df["type"] == "Movie"
    ).sum()

    movie_pct = (
        total_movies / total_titles * 100
        if total_titles > 0 else 0
    )

    if not top_genres.empty:

        leading_genre = top_genres.iloc[0]["Genre"]

        genre_count = top_genres.iloc[0]["Total Titles"]

    else:

        leading_genre = "Unavailable"
        genre_count = 0

    if not top_countries.empty:

        leading_country = top_countries.iloc[0]["Country"]

        country_count = top_countries.iloc[0]["Total Titles"]

    else:

        leading_country = "Unavailable"
        country_count = 0

    st.markdown(
        f"""
        <div class="insight">
            <b>Content Mix:</b>
            Movies account for {movie_pct:.1f}% of the
            selected catalogue.
        </div>

        <div class="insight">
            <b>Leading Genre:</b>
            {leading_genre} is the most represented genre
            with {genre_count:,} titles.
        </div>

        <div class="insight">
            <b>Leading Country:</b>
            {leading_country} has the highest number of
            country-title entries ({country_count:,}).
        </div>

        <div class="insight">
            <b>Catalogue Size:</b>
            The selected filters contain {total_titles:,}
            titles.
        </div>
        """,
        unsafe_allow_html=True
    )

    # Peak content addition year
    if not growth_data.empty:

        peak = growth_data.loc[
            growth_data["Titles Added"].idxmax()
        ]

        st.markdown(
            f"""
            <div class="insight">
                <b>Content Addition Peak:</b>
                {int(peak["added_year"])} recorded the highest
                number of additions ({int(peak["Titles Added"]):,} titles).
            </div>
            """,
            unsafe_allow_html=True
        )

else:

    st.warning("No records available for selected filters.")




# ==========================================
# 17. SEARCH NETFLIX TITLES
# ==========================================

st.markdown(
    '<div class="section-title">10 / Explore Netflix Catalogue</div>',
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="
        color: #9999A5;
        font-size: 13px;
        margin-bottom: 15px;
    ">
        Discover movies and TV shows from the Netflix catalogue.
        Search by title and explore the available content details.
    </div>
    """,
    unsafe_allow_html=True
)

# SEARCH INPUT
search_term = st.text_input(
    "Search for a Movie or TV Show",
    placeholder="Search titles such as Stranger Things, Extraction...",
    help="Enter a movie or TV show title."
)

# FILTER SEARCH RESULTS
search_df = filtered_df.copy()

if search_term:
    search_df = search_df[
        search_df["title"].str.contains(
            search_term,
            case=False,
            na=False,
            regex=False
        )
    ]

# DISPLAY COLUMNS
display_columns = [
    "show_id",
    "title",
    "type",
    "director",
    "country",
    "release_year",
    "rating",
    "duration",
    "listed_in"
]

# SEARCH RESULT SUMMARY
st.markdown(
    f"""
    <div style="
        background: linear-gradient(
            110deg,
            rgba(229,9,20,0.13),
            rgba(25,25,32,0.85)
        );
        border: 1px solid rgba(229,9,20,0.25);
        border-radius: 12px;
        padding: 16px 20px;
        margin: 15px 0;
    ">
        <div style="
            color: #9999A5;
            font-size: 11px;
            letter-spacing: 1.5px;
            font-weight: 600;
        ">
            CATALOGUE SEARCH RESULTS
        </div>
        <div style="
            color: #FFFFFF;
            font-size: 25px;
            font-weight: 800;
            margin-top: 5px;
        ">
            {len(search_df):,}
            <span style="
                color: #9999A5;
                font-size: 13px;
                font-weight: 500;
            "> matching titles</span>
        </div>
    </div>
    """,
    unsafe_allow_html=True
)

# DISPLAY RESULTS
if not search_df.empty:

    st.dataframe(
        search_df[display_columns],
        use_container_width=True,
        hide_index=True,
        height=450,
        column_config={
            "show_id": st.column_config.TextColumn("ID"),
            "title": st.column_config.TextColumn("Title", width="large"),
            "type": st.column_config.TextColumn("Content Type"),
            "director": st.column_config.TextColumn("Director"),
            "country": st.column_config.TextColumn("Country"),
            "release_year": st.column_config.NumberColumn("Release Year"),
            "rating": st.column_config.TextColumn("Rating"),
            "duration": st.column_config.TextColumn("Duration"),
            "listed_in": st.column_config.TextColumn("Genres", width="large")
        }
    )

else:

    st.info(
        "No matching titles found. Try another title or adjust your sidebar filters."
    )

st.caption(
    "Search results reflect the currently selected sidebar filters."
)





# ==========================================
# 16. DOWNLOAD FILTERED DATASET
# ==========================================

import io
import html
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.pagesizes import A3, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    LongTable,
    TableStyle
)

st.markdown("---")

st.markdown(
    '<div class="section-title">11 / Export Your Data</div>',
    unsafe_allow_html=True
)

st.markdown("### Export Netflix Catalogue")

st.caption(
    "Download the complete filtered Netflix dataset "
    "in CSV or PDF format."
)

# ==========================================
# EXPORT STATISTICS
# ==========================================

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Records to Export",
        f"{len(filtered_df):,}"
    )

with col2:
    st.metric(
        "Dataset Columns",
        f"{len(filtered_df.columns):,}"
    )

# ==========================================
# CSV DOWNLOAD
# ==========================================

cleaned_csv = filtered_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Filtered Dataset (CSV)",
    data=cleaned_csv,
    file_name="netflix_cleaned_data.csv",
    mime="text/csv",
    use_container_width=True
)

st.markdown("### PDF Export")

# ==========================================
# PDF GENERATION FUNCTION
# ==========================================

def generate_pdf(dataframe):

    buffer = io.BytesIO()

    page_size = landscape(A3)

    document = SimpleDocTemplate(
        buffer,
        pagesize=page_size,
        rightMargin=10 * mm,
        leftMargin=10 * mm,
        topMargin=12 * mm,
        bottomMargin=15 * mm
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "PDFTitle",
        parent=styles["Title"],
        fontSize=17,
        textColor=colors.HexColor("#E50914"),
        alignment=TA_CENTER,
        spaceAfter=8
    )

    info_style = ParagraphStyle(
        "PDFInfo",
        parent=styles["Normal"],
        fontSize=8,
        alignment=TA_CENTER,
        spaceAfter=10
    )

    cell_style = ParagraphStyle(
        "PDFCell",
        parent=styles["Normal"],
        fontSize=5,
        leading=6,
        wordWrap="CJK"
    )

    header_style = ParagraphStyle(
        "PDFHeader",
        parent=cell_style,
        fontName="Helvetica-Bold",
        textColor=colors.white,
        alignment=TA_CENTER
    )

    story = []

    story.append(
        Paragraph(
            "NETFLIX CONTENT INTELLIGENCE",
            title_style
        )
    )

    story.append(
        Paragraph(
            "COMPLETE FILTERED DATASET REPORT",
            info_style
        )
    )

    story.append(
        Paragraph(
            f"Generated: {datetime.now().strftime('%d %B %Y, %I:%M %p')}"
            f" | Records: {len(dataframe):,}"
            f" | Columns: {len(dataframe.columns):,}",
            info_style
        )
    )

    story.append(Spacer(1, 8))

    # ======================================
    # TABLE HEADERS
    # ======================================

    headers = [
        Paragraph(html.escape(str(col)), header_style)
        for col in dataframe.columns
    ]

    table_data = [headers]

    # ======================================
    # ALL DATASET RECORDS
    # ======================================

    for row in dataframe.itertuples(index=False, name=None):

        formatted_row = []

        for value in row:

            if pd.isna(value):
                value = ""

            cell_text = html.escape(str(value))
            cell_text = cell_text.replace("\n", "<br/>")

            formatted_row.append(
                Paragraph(cell_text, cell_style)
            )

        table_data.append(formatted_row)

    # ======================================
    # COLUMN WIDTHS
    # ======================================

    page_width, page_height = page_size

    available_width = (
        page_width
        - document.leftMargin
        - document.rightMargin
    )

    weights = []

    for column in dataframe.columns:

        name = str(column).lower()

        if name == "description":
            weights.append(5.0)
        elif name in ["cast", "listed_in"]:
            weights.append(3.0)
        elif name in ["title", "director", "country"]:
            weights.append(2.5)
        else:
            weights.append(1.3)

    total_weight = sum(weights)

    column_widths = [
        available_width * weight / total_weight
        for weight in weights
    ]

    # ======================================
    # MULTI-PAGE TABLE
    # ======================================

    dataset_table = LongTable(
        table_data,
        colWidths=column_widths,
        repeatRows=1,
        splitByRow=1
    )

    dataset_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#191920")),

            ("GRID", (0, 0), (-1, -1),
             0.25, colors.HexColor("#CCCCCC")),

            ("VALIGN", (0, 0), (-1, -1), "TOP"),

            ("LEFTPADDING", (0, 0), (-1, -1), 3),
            ("RIGHTPADDING", (0, 0), (-1, -1), 3),

            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),

            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, colors.HexColor("#F0F0F0")])
        ])
    )

    story.append(dataset_table)

    # ======================================
    # PAGE NUMBER
    # ======================================

    def add_page_number(canvas, document):

        canvas.saveState()

        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)

        canvas.drawCentredString(
            page_width / 2,
            8 * mm,
            f"NETFLIX CONTENT INTELLIGENCE | PAGE {document.page}"
        )

        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_page_number,
        onLaterPages=add_page_number
    )

    buffer.seek(0)

    return buffer.getvalue()


# ==========================================
# GENERATE PDF ON USER REQUEST
# ==========================================

if "netflix_pdf_data" not in st.session_state:
    st.session_state["netflix_pdf_data"] = None

if st.button(
    "Generate Complete PDF Report",
    use_container_width=True
):

    if filtered_df.empty:

        st.warning("No records available for PDF export.")

    else:

        with st.spinner("Generating your complete PDF report..."):

            try:
                st.session_state["netflix_pdf_data"] = (
                    generate_pdf(filtered_df)
                )

                st.success("Your PDF report is ready!")

            except Exception as error:

                st.error(f"PDF generation failed: {error}")

                st.session_state["netflix_pdf_data"] = None


# ==========================================
# PDF DOWNLOAD BUTTON
# ==========================================

if st.session_state["netflix_pdf_data"] is not None:

    st.download_button(
        label="Download Complete Dataset (PDF)",
        data=st.session_state["netflix_pdf_data"],
        file_name="netflix_complete_dataset.pdf",
        mime="application/pdf",
        use_container_width=True
    )

st.caption(
    "EXPORT FORMATS: CSV + PDF | ALL FILTERED RECORDS INCLUDED"
)



# ==========================================
# 19. DASHBOARD FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    "## :red[NETFLIX] CONTENT INTELLIGENCE"
)

st.caption(
    "TRANSFORMING STREAMING DATA INTO INSIGHTS"
)

st.markdown(
    "**Crafted with** :  Python · Pandas · Plotly · Streamlit"
)

st.caption(
    "DATA • DISCOVERY • DECISIONS"
)


