import streamlit as st
import requests

# NOTE: st.container(key=...) requires Streamlit >= 1.32
#       st.toggle requires Streamlit >= 1.26


def raw_html(html: str):
    """
    Render multi-line HTML through st.markdown safely.
    Streamlit's markdown parser follows CommonMark: a line indented 4+ spaces
    (especially one that follows a blank line) is treated as a literal code
    block instead of HTML. Our multi-line HTML/CSS strings are indented for
    source readability, which was tripping that rule and printing raw tags
    on the page. Stripping each line's leading whitespace before rendering
    avoids that entirely.
    """
    lines = [line.strip() for line in html.strip("\n").split("\n")]
    st.markdown("\n".join(lines), unsafe_allow_html=True)

# ---------------------------------
# PAGE CONFIG
# ---------------------------------

st.set_page_config(
    page_title="Spotify Track Popularity Predictor",
    page_icon="🎵",
    layout="centered"
)

# ---------------------------------
# FONTS + GLOBAL CSS
# ---------------------------------

CSS = """
<style>

@import url('https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=Baloo+2:wght@500;600;700;800&family=Poppins:wght@400;500;600&display=swap');

:root{
    --cream:#FBF3E7;
    --lime:#DCEA52;
    --lime-dark:#C7D63C;
    --purple:#7C4DC4;
    --purple-deep:#54308F;
    --purple-light:#CBB9F3;
    --coral:#FF6F5E;
    --coral-deep:#E14C3A;
    --ink:#1B1B1B;
    --white:#FFFFFF;
}

html, body, [class*="css"]{
    font-family:'Poppins', sans-serif;
}

.stApp{
    background:var(--cream);
}

#MainMenu{visibility:hidden;}
footer{visibility:hidden;}
header{visibility:hidden;}

.block-container{
    padding-top:1.6rem;
    padding-bottom:2.5rem;
    max-width:900px;
}

/* ============ HERO ============ */

.hero-wrap{
    position:relative;
    background:var(--lime);
    border:4px solid var(--ink);
    border-radius:36px;
    padding:56px 40px 44px;
    overflow:hidden;
    margin-bottom:28px;
    box-shadow:0 10px 0 rgba(0,0,0,0.10);
}

.checker-corner{
    position:absolute;
    top:-4px; left:-4px;
    width:120px; height:120px;
    background-image:repeating-conic-gradient(var(--purple) 0% 25%, #ffffff 0% 50%);
    background-size:30px 30px;
    border-bottom-right-radius:40px;
    border-right:4px solid var(--ink);
    border-bottom:4px solid var(--ink);
}

.sparkle{
    position:absolute;
    color:var(--purple);
    font-size:20px;
}
.sparkle.s1{top:16%; left:7%; color:var(--coral); font-size:15px;}
.sparkle.s2{top:9%; left:16%; font-size:19px;}
.sparkle.s3{top:63%; left:5%; font-size:17px; color:var(--coral);}
.sparkle.s4{top:24%; right:33%; font-size:15px;}

.cloud-eyes{position:absolute; top:64px; left:26px;}
.note-icon{
    position:absolute; top:132px; left:74px;
    font-size:24px; color:var(--purple);
    transform:rotate(-14deg);
}

.badge-pill{
    position:absolute;
    top:24px; left:50%;
    transform:translateX(-50%);
    background:var(--purple);
    color:var(--cream);
    font-family:'Baloo 2', sans-serif;
    font-weight:800;
    font-size:12.5px;
    letter-spacing:1.5px;
    padding:9px 22px;
    border-radius:999px;
    border:3px solid var(--ink);
    white-space:nowrap;
}

.starburst{
    position:absolute;
    top:16px; right:20px;
    width:104px; height:104px;
}
.starburst-shape{
    position:absolute; inset:0;
    background:var(--coral);
    border-radius:18px;
    border:3px solid var(--ink);
}
.starburst-shape.rotate{ transform:rotate(24deg); }
.starburst-text{
    position:relative; z-index:2;
    display:flex; align-items:center; justify-content:center;
    height:100%; text-align:center;
    font-family:'Baloo 2', sans-serif;
    font-weight:800; font-size:10.5px;
    color:var(--ink); line-height:1.3;
    padding:0 10px;
}

.mascot{
    position:absolute;
    bottom:-4px; right:30px;
}

.hero-title{
    text-align:center;
    font-family:'Bagel Fat One', cursive;
    line-height:0.98;
    margin:78px 0 10px;
    text-shadow:3px 3px 0 rgba(0,0,0,0.12);
}
.hero-title span{
    display:inline-block;
    font-size:clamp(28px, 6.2vw, 54px);
}
.t-purple{ color:var(--purple); }
.t-ink{ color:var(--ink); }
.t-coral{ color:var(--coral); }

.subtitle-pill{
    text-align:center;
    max-width:520px;
    margin:16px auto 0;
    background:var(--cream);
    border:3px solid var(--ink);
    border-radius:999px;
    padding:10px 22px;
    font-family:'Baloo 2', sans-serif;
    font-weight:700;
    font-size:13.5px;
    color:var(--ink);
}

/* ============ TRACK CARD ============ */

.st-key-track_card{
    background:var(--coral);
    border:4px solid var(--ink);
    border-radius:32px;
    padding:12px 34px 8px;
    margin-bottom:26px;
    box-shadow:0 10px 0 rgba(0,0,0,0.10);
}

.card-heading{
    text-align:center;
    font-family:'Baloo 2', sans-serif;
    font-weight:800;
    font-size:21px;
    color:var(--ink);
    background:var(--cream);
    border:3px solid var(--ink);
    border-radius:999px;
    padding:10px 24px;
    margin:-26px auto 24px;
    width:fit-content;
    box-shadow:0 4px 0 rgba(0,0,0,0.15);
}

.field-label{
    font-family:'Baloo 2', sans-serif;
    font-weight:800;
    font-size:14.5px;
    text-transform:uppercase;
    color:var(--ink);
    margin-bottom:6px;
    letter-spacing:0.3px;
}

.value-badge{
    background:var(--white);
    border:3px solid var(--ink);
    border-radius:12px;
    text-align:center;
    font-family:'Baloo 2', sans-serif;
    font-weight:800;
    color:var(--purple-deep);
    padding:10px 6px;
    margin-top:2px;
    font-size:14px;
    white-space:nowrap;
    box-shadow:0 3px 0 rgba(0,0,0,0.12);
}

.field-caption{
    display:flex;
    justify-content:space-between;
    gap:8px;
    font-family:'Baloo 2', sans-serif;
    font-size:11px;
    font-weight:600;
    color:rgba(27,27,27,0.68);
    margin:6px 2px 32px;
}
.field-caption span:nth-child(2){
    text-align:center;
    flex:1;
    text-transform:none;
    font-weight:500;
}

/* Streamlit widget label spacing tightened since we render our own */
.st-key-track_card [data-testid="stWidgetLabel"]{
    display:none;
}

/* Extra breathing room between the two field columns and around the card */
.st-key-track_card{
    padding:22px 40px 30px;
}
.st-key-track_card div[data-testid="stHorizontalBlock"]{
    gap:1.6rem;
}
.st-key-track_card div[data-testid="column"]{
    padding:0 4px;
}

/* Sliders — solid black track/fill/thumb.
   Baseweb sets the filled portion's color via an inline style rather than
   a class, so a depth-based selector can miss it (that's why the fill was
   still showing Streamlit's default red). The [style*="background"]
   selector below catches that inline-styled element directly, regardless
   of exactly how deep it sits in the DOM. */
div[data-baseweb="slider"]{
    padding:10px 0 4px !important;
}
.st-key-track_card [data-testid*="TickBar"]{
    display:none !important;   /* Streamlit's own min/max labels — we render our own caption row below each slider, so the built-in ones were duplicating that info */
}
div[data-baseweb="slider"] > div > div{
    background:#ffffff !important;
    height:10px !important;
    border-radius:8px !important;
    border:2.5px solid var(--ink) !important;
}
div[data-baseweb="slider"] > div > div > div{
    height:10px !important;
    border-radius:6px !important;
}
div[data-baseweb="slider"] [style*="background"]{
    background:var(--ink) !important;
    background-color:var(--ink) !important;
}
div[data-baseweb="slider"] [role="slider"]{
    width:22px !important;
    height:22px !important;
    background-color:var(--ink) !important;
    border:3px solid #ffffff !important;
    box-shadow:0 0 0 2.5px var(--ink), 0 3px 0 rgba(0,0,0,0.35) !important;
}
div[data-baseweb="slider"] [role="slider"]:hover,
div[data-baseweb="slider"] [role="slider"]:focus{
    background-color:#000000 !important;
}
/* the current-value bubble that floats above the thumb while dragging */
div[data-baseweb="slider"] *{
    color:var(--ink) !important;
}

/* Selectbox — force a light, on-brand look regardless of browser theme */
div[data-baseweb="select"] > div{
    background:var(--white) !important;
    border:3px solid var(--ink) !important;
    border-radius:14px !important;
}
div[data-baseweb="select"] > div > div{
    background:var(--white) !important;
    color:var(--ink) !important;
    font-family:'Baloo 2', sans-serif !important;
    font-weight:700 !important;
}
div[data-baseweb="select"] svg{
    fill:var(--ink) !important;
}
ul[data-testid="stSelectboxVirtualDropdown"]{
    background:var(--white) !important;
    border:3px solid var(--ink) !important;
    border-radius:14px !important;
}
ul[data-testid="stSelectboxVirtualDropdown"] li{
    background:var(--white) !important;
    color:var(--ink) !important;
    font-family:'Baloo 2', sans-serif !important;
    font-weight:600 !important;
}
ul[data-testid="stSelectboxVirtualDropdown"] li:hover{
    background:var(--purple-light) !important;
}

/* Toggle */
.st-key-track_card div[data-testid="stToggle"]{
    margin-top:14px;
}
div[data-testid="stToggle"] label div[data-baseweb="checkbox"] > div:first-child{
    background-color:var(--purple-light) !important;
    border:3px solid var(--ink) !important;
}
div[data-testid="stToggle"] label div[data-baseweb="checkbox"] div[aria-checked="true"]{
    background-color:var(--coral-deep) !important;
}
div[data-testid="stToggle"] p{
    font-family:'Baloo 2', sans-serif !important;
    font-weight:800 !important;
    text-transform:uppercase;
    font-size:14px !important;
    color:var(--ink) !important;
}

/* ============ PREDICT BUTTON ROW ============ */

.speech-bubble{
    background:var(--white);
    border:3px solid var(--ink);
    border-radius:16px;
    padding:8px 20px;
    font-family:'Baloo 2', sans-serif;
    font-weight:800;
    font-size:13.5px;
    text-align:center;
    width:fit-content;
    margin:0 auto 4px;
    position:relative;
}
.speech-bubble::after{
    content:"";
    position:absolute;
    left:50%; bottom:-12px;
    transform:translateX(-50%);
    border-width:9px 8px 0;
    border-style:solid;
    border-color:var(--ink) transparent transparent;
}
.speech-bubble::before{
    content:"";
    position:absolute;
    left:50%; bottom:-8px;
    transform:translateX(-50%);
    border-width:7px 6px 0;
    border-style:solid;
    border-color:var(--white) transparent transparent;
    z-index:1;
}

.side-deco{
    text-align:center;
    font-size:34px;
    margin-top:14px;
}

.stButton{
    display:flex;
    justify-content:center;
    margin-top:6px;
}
.stButton > button{
    background:var(--lime) !important;
    color:var(--ink) !important;
    font-family:'Baloo 2', sans-serif !important;
    font-weight:800 !important;
    font-size:19px !important;
    border:4px solid var(--ink) !important;
    border-radius:999px !important;
    padding:12px 44px !important;
    box-shadow:0 6px 0 var(--ink) !important;
    transition:transform .08s ease, box-shadow .08s ease;
}
.stButton > button:hover{
    background:var(--lime-dark) !important;
    transform:translateY(2px);
    box-shadow:0 4px 0 var(--ink) !important;
}
.stButton > button:active{
    transform:translateY(6px);
    box-shadow:0 0 0 var(--ink) !important;
}

/* ============ RESULT PANEL ============ */

.st-key-result_panel{
    background:var(--purple-light);
    border:4px solid var(--ink);
    border-radius:32px;
    padding:26px 20px;
    margin-top:22px;
    box-shadow:0 10px 0 rgba(0,0,0,0.10);
}
.result-flex{
    display:flex;
    align-items:center;
    justify-content:center;
    gap:28px;
    flex-wrap:wrap;
}
.result-col{ text-align:center; min-width:180px; }
.result-divider{
    width:3px; height:70px;
    background:var(--ink);
    opacity:0.3;
    border-radius:2px;
}
.result-eyebrow{
    font-family:'Baloo 2', sans-serif;
    font-weight:800;
    font-size:12.5px;
    letter-spacing:1.2px;
    color:var(--purple-deep);
    margin-bottom:6px;
}
.result-status{
    font-family:'Bagel Fat One', cursive;
    font-size:25px;
    color:var(--ink);
}
.result-percent{
    font-family:'Bagel Fat One', cursive;
    font-size:38px;
    color:var(--coral-deep);
}

/* ============ FOOTER FLOOR ============ */

.floor-wrap{ position:relative; margin-top:30px; padding-bottom:26px; }
.floor-bar{
    height:64px;
    border-radius:22px;
    border:4px solid var(--ink);
    background-image:repeating-conic-gradient(var(--purple) 0% 25%, var(--ink) 0% 50%);
    background-size:36px 36px;
}
.char-left{ position:absolute; left:6px; bottom:-8px; }
.char-right{ position:absolute; right:6px; bottom:-8px; }

/* Streamlit alert box restyle */
div[data-testid="stAlert"]{
    border-radius:18px !important;
    border:3px solid var(--ink) !important;
    font-family:'Baloo 2', sans-serif !important;
    font-weight:600 !important;
}

</style>
"""
raw_html(CSS)

# ---------------------------------
# HERO SECTION
# ---------------------------------

raw_html("""
<div class="hero-wrap">
    <div class="checker-corner"></div>

    <span class="sparkle s1">&#10022;</span>
    <span class="sparkle s2">&#10023;</span>
    <span class="sparkle s3">&#10022;</span>
    <span class="sparkle s4">&#10023;</span>

    <div class="cloud-eyes">
        <svg width="76" height="50" viewBox="0 0 76 50">
            <ellipse cx="20" cy="30" rx="18" ry="15" fill="#fff" stroke="#1B1B1B" stroke-width="2.5"/>
            <ellipse cx="38" cy="19" rx="20" ry="17" fill="#fff" stroke="#1B1B1B" stroke-width="2.5"/>
            <ellipse cx="56" cy="30" rx="16" ry="13" fill="#fff" stroke="#1B1B1B" stroke-width="2.5"/>
            <rect x="10" y="30" width="56" height="13" rx="6.5" fill="#fff" stroke="#1B1B1B" stroke-width="2.5"/>
            <circle cx="30" cy="25" r="3" fill="#1B1B1B"/>
            <circle cx="46" cy="25" r="3" fill="#1B1B1B"/>
        </svg>
    </div>
    <div class="note-icon">&#9835;</div>

    <div class="badge-pill">&#10022; TURN UP THE VIBES &#10022;</div>

    <div class="starburst">
        <div class="starburst-shape"></div>
        <div class="starburst-shape rotate"></div>
        <span class="starburst-text">BE HEARD<br>BE LOVED</span>
    </div>

    <div class="mascot">
        <svg width="112" height="132" viewBox="0 0 130 150">
            <path d="M35 5 h60 a15 15 0 0 1 15 15 v6 h-90 v-6 a15 15 0 0 1 15 -15 z" fill="#FF6F5E" stroke="#1B1B1B" stroke-width="3"/>
            <rect x="15" y="35" width="100" height="80" rx="18" fill="#CBB9F3" stroke="#1B1B1B" stroke-width="3"/>
            <circle cx="45" cy="75" r="20" fill="#fff" stroke="#1B1B1B" stroke-width="3"/>
            <circle cx="45" cy="75" r="7" fill="#1B1B1B"/>
            <circle cx="85" cy="75" r="20" fill="#fff" stroke="#1B1B1B" stroke-width="3"/>
            <circle cx="85" cy="75" r="7" fill="#1B1B1B"/>
            <line x1="16" y1="128" x2="10" y2="148" stroke="#1B1B1B" stroke-width="7" stroke-linecap="round"/>
            <line x1="114" y1="128" x2="120" y2="148" stroke="#1B1B1B" stroke-width="7" stroke-linecap="round"/>
        </svg>
    </div>

    <h1 class="hero-title">
        <span class="t-purple">SPOTIFY</span><br>
        <span class="t-ink">TRACK</span><br>
        <span class="t-coral">POPULARITY</span><br>
        <span class="t-purple">PREDICTOR</span>
    </h1>

    <div class="subtitle-pill">LET'S FIND OUT IF YOUR TRACK HAS HIT POTENTIAL! &#9829;</div>
</div>
""")

# ---------------------------------
# HELPER: styled slider with value badge + min/max caption
# ---------------------------------

def styled_slider(label, icon, min_v, max_v, default, step=None,
                   help_text="", fmt="{:.2f}", unit="", key=None):
    st.markdown(f'<div class="field-label">{icon} {label}</div>', unsafe_allow_html=True)
    c1, c2 = st.columns([4, 1.3])
    with c1:
        val = st.slider(label, min_v, max_v, default, step=step,
                         label_visibility="collapsed", key=key)
    with c2:
        st.markdown(f'<div class="value-badge">{fmt.format(val)}{unit}</div>', unsafe_allow_html=True)
    st.markdown(
        f'<div class="field-caption">'
        f'<span>{fmt.format(min_v)}{unit}</span>'
        f'<span>{help_text}</span>'
        f'<span>{fmt.format(max_v)}{unit}</span>'
        f'</div>',
        unsafe_allow_html=True
    )
    return val


# ---------------------------------
# TRACK CARD
# ---------------------------------

with st.container(key="track_card"):

    st.markdown('<div class="card-heading">&#127804; TELL US ABOUT YOUR TRACK &#127804;</div>',
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        song_length = styled_slider(
            "Song Length (seconds)", "&#9201;", 60, 600, 210, step=1,
            fmt="{:.0f}", unit=" s", key="song_length"
        )
        dance_vibe = styled_slider(
            "Dance Energy", "&#128131;", 0.0, 1.0, 0.75, step=0.01,
            help_text="How suitable is the song for dancing?", key="dance_vibe"
        )
        energy = styled_slider(
            "Energy Level", "&#9889;", 0.0, 1.0, 0.80, step=0.01,
            help_text="How energetic does the song feel?", key="energy"
        )
        mood = styled_slider(
            "Mood / Positivity", "&#128522;", 0.0, 1.0, 0.70, step=0.01,
            help_text="0 = sad mood, 1 = happy mood", key="mood"
        )

        st.markdown('<div class="field-label">&#127928; Music Genre</div>', unsafe_allow_html=True)
        genre = st.selectbox(
            "Music Genre",
            ["pop", "rock", "hip-hop", "electronic", "jazz", "classical", "new-age"],
            label_visibility="collapsed",
            key="genre"
        )

    with col2:
        speed = styled_slider(
            "Song Speed (Tempo)", "&#127939;", 50, 220, 120, step=1,
            help_text="How fast the song feels", fmt="{:.0f}", unit=" BPM", key="speed"
        )
        sound_strength = styled_slider(
            "Sound Intensity", "&#128266;", -60.0, 0.0, -5.2, step=0.1,
            help_text="Overall loudness level", fmt="{:.1f}", unit=" dB", key="sound_strength"
        )
        acoustic = styled_slider(
            "Acoustic Feeling", "&#127931;", 0.0, 1.0, 0.10, step=0.01, key="acoustic"
        )
        vocals = styled_slider(
            "Voice / Rap Presence", "&#127908;", 0.0, 1.0, 0.04, step=0.01, key="vocals"
        )
        live = styled_slider(
            "Live Performance Feel", "&#128588;", 0.0, 1.0, 0.08, step=0.01, key="live"
        )

    st.markdown("<div style='margin-top:4px;'></div>", unsafe_allow_html=True)
    explicit = st.toggle("&#128286; Explicit Content", key="explicit")
    st.markdown("<div style='margin-top:6px;'></div>", unsafe_allow_html=True)

# ---------------------------------
# PREDICT BUTTON
# ---------------------------------

st.markdown('<div class="speech-bubble">LET\'S GO! &#127925;</div>', unsafe_allow_html=True)

col_a, col_b, col_c = st.columns([1, 2, 1])
with col_a:
    st.markdown('<div class="side-deco">&#129304;</div>', unsafe_allow_html=True)
with col_c:
    st.markdown('<div class="side-deco">&#128526;&#127804;</div>', unsafe_allow_html=True)
with col_b:
    predict_clicked = st.button("&#128640; Predict Popularity")

# ---------------------------------
# PREDICTION LOGIC (unchanged)
# ---------------------------------

if predict_clicked:

    payload = {
        "duration_ms": song_length * 1000,
        "explicit": explicit,
        "danceability": dance_vibe,
        "energy": energy,
        "key": 5,
        "loudness": sound_strength,
        "mode": 1,
        "speechiness": vocals,
        "acousticness": acoustic,
        "instrumentalness": 0.0,
        "liveness": live,
        "valence": mood,
        "tempo": speed,
        "time_signature": 4,
        "track_genre": genre
    }

    try:
        import requests
        import streamlit as st

        # FastAPI URL
        API_URL = st.secrets.get(
            "API_URL",
            "https://spotify-tracks-audio-popularity-predictor.onrender.com/"
        )

        response = requests.post(
            f"{API_URL}/predict",
            json=payload,
            timeout=30
        )

        response.raise_for_status()

        result = response.json()
        probability = result["probability"] * 100

        if result["prediction"] == 1:
            status_word = "POPULAR TRACK &#128293;"
        else:
            status_word = "NEEDS MORE REACH &#127911;"

        with st.container(key="result_panel"):
            raw_html(f"""
            <div class="result-flex">
                <div class="result-col">
                    <div class="result-eyebrow">&#10022; RESULT &#10022;</div>
                    <div class="result-status">{status_word}</div>
                </div>
                <div class="result-divider"></div>
                <div class="result-col">
                    <div class="result-eyebrow">POPULARITY CONFIDENCE</div>
                    <div class="result-percent">{probability:.2f}%</div>
                </div>
            </div>
            """)

    except Exception:
        st.error("FastAPI server is not running.")

# ---------------------------------
# FOOTER FLOOR
# ---------------------------------

raw_html("""
<div class="floor-wrap">
    <div class="floor-bar"></div>
    <div class="char-left">
        <svg width="92" height="108" viewBox="0 0 110 130">
            <circle cx="55" cy="55" r="50" fill="#1B1B1B"/>
            <circle cx="55" cy="55" r="38" fill="none" stroke="#4a4a4a" stroke-width="1.5"/>
            <circle cx="55" cy="55" r="27" fill="none" stroke="#4a4a4a" stroke-width="1.5"/>
            <circle cx="55" cy="55" r="14" fill="#CBB9F3" stroke="#1B1B1B" stroke-width="3"/>
            <circle cx="55" cy="55" r="4" fill="#1B1B1B"/>
            <line x1="30" y1="103" x2="20" y2="126" stroke="#1B1B1B" stroke-width="7" stroke-linecap="round"/>
            <line x1="80" y1="103" x2="90" y2="126" stroke="#1B1B1B" stroke-width="7" stroke-linecap="round"/>
        </svg>
    </div>
    <div class="char-right">
        <svg width="84" height="100" viewBox="0 0 100 120">
            <g fill="#fff" stroke="#1B1B1B" stroke-width="2.5">
                <circle cx="50" cy="20" r="16"/>
                <circle cx="80" cy="40" r="16"/>
                <circle cx="80" cy="70" r="16"/>
                <circle cx="50" cy="90" r="16"/>
                <circle cx="20" cy="70" r="16"/>
                <circle cx="20" cy="40" r="16"/>
            </g>
            <circle cx="50" cy="55" r="22" fill="#FFE27A" stroke="#1B1B1B" stroke-width="3"/>
            <rect x="30" y="48" width="40" height="10" rx="5" fill="#1B1B1B"/>
            <circle cx="38" cy="53" r="7" fill="#1B1B1B"/>
            <circle cx="62" cy="53" r="7" fill="#1B1B1B"/>
        </svg>
    </div>
</div>
""")