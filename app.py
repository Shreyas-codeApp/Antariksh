import streamlit as st
import streamlit_lottie as st_lottie
from streamlit_option_menu import option_menu
import base64
from streamlit_lottie import st_lottie
import json
import time
st.set_page_config(
    page_title="Astronomy",
    page_icon="🌃",
    layout="wide")

if "enter" not in st.session_state:
    st.session_state["enter"] = False
if "milestone_index" not in st.session_state:
    st.session_state.milestone_index = 0
if "discovery_index" not in st.session_state:
    st.session_state.discovery_index = 0


def run_rocket_loader(
    json_path: str,
    total_time: float = 3.0,
    height: int = 280,
    speed: float = 1.0,
    key: str = "rocket_loader_done"
):
    if key not in st.session_state:
        st.session_state[key] = False

    if st.session_state[key]:
        return

    # Placeholders (so we can delete everything cleanly)
    container = st.empty()
    progress_bar = st.empty()
    text_placeholder = st.empty()

    with open(json_path) as f:
        animation = json.load(f)

    with container:
        st_lottie(
            animation,
            height=height,
            speed=speed,
            loop=False,
            quality="high"
        )

    steps = 30
    sleep_time = total_time / steps
    dots = ["", ".", "..", "..."]

    for i in range(steps):
        progress_bar.progress((i + 1) / steps)
        text_placeholder.markdown(
            f"<p style='text-align:center; font-size:1.1rem;'>"
            f"Loading{dots[i % 4]}</p>",
            unsafe_allow_html=True
        )
        time.sleep(sleep_time)

    # Fade-out effect (visual smoothness)
    text_placeholder.markdown(
        "<p style='text-align:center; opacity:0.5;'>Loading...</p>",
        unsafe_allow_html=True
    )
    time.sleep(0.4)

    # HARD REMOVE everything
    container.empty()
    progress_bar.empty()
    text_placeholder.empty()

    st.session_state[key] = True
    st.rerun()
def img_to_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode("utf-8")
def render_milestone_card(
    mission_name,
    mission_type,
    agency,
    year,
    description,
    img1,
    img2,
    flag
):
    # Convert bytes to base64 strings if they are not already
    img1 = base64.b64encode(img1).decode() if isinstance(img1, bytes) else img1
    img2 = base64.b64encode(img2).decode() if isinstance(img2, bytes) else img2
    flag = base64.b64encode(flag).decode() if isinstance(flag, bytes) else flag

    st.markdown(f"""
    <div class="milestone-card"
        style="
        background: radial-gradient(circle at top, #1a1a2e, #000);
        border-radius: 20px;
        padding: 22px;
        box-shadow: 0 0 25px rgba(138,43,226,0.35);
        margin-bottom: 25px;
        position: relative;
        color: #eaeaea;
    ">

    <!-- YEAR -->
    <div style="
        position:absolute;
        top:18px;
        right:24px;
        font-family: Orbitron;
        color:#b388ff;
        font-size:14px;">
        {year}
    </div>

    <!-- MISSION NAME -->
    <div style="
        text-align:center;
        font-family: Orbitron;
        font-size:28px;
        letter-spacing:1.5px;
        margin-bottom:12px;
        text-shadow: 0 0 12px rgba(173,216,230,0.6);">
        {mission_name}
    </div>

    <!-- META ROW -->
    <div style="
        display:flex;
        justify-content:space-between;
        align-items:center;
        font-family: Rajdhani;
        font-size:15px;
        margin-bottom:12px;">

    <div>🚀 <b>{mission_type}</b></div>

    <div style="text-align:right">
        <b>{agency}</b><br>
        <img src="data:image/png;base64,{flag}" width="102">
    </div>
    </div>

    <!-- DESCRIPTION -->
    <div style="
        font-family: Rajdhani;
        font-size:16px;
        line-height:1.6;
        color:#dcdcff;
        margin-bottom:16px;">
        {description}
    </div>

    <!-- IMAGES -->
    <div style="display:flex; gap:14px;">
        <img src="data:image/png;base64,{img1}" style="
            width:20%;
            border-radius:12px;
            box-shadow:0 0 12px rgba(100,149,237,0.4);">
        <img src="data:image/png;base64,{img2}" style="
            width:20%;
            border-radius:12px;
            box-shadow:0 0 12px rgba(100,149,237,0.4);">
    </div>

    </div>
    """, unsafe_allow_html=True)
def render_discovery_card(
    title,
    date,
    discoverer_name,
    discoverer_img,
    discovery_img,
    description
):
    st.markdown(f"""
    <div style="
    display:flex;
    gap:28px;
    align-items:center;
    background: linear-gradient(
        180deg,
        rgba(20,20,45,0.96),
        rgba(0,0,0,0.96)
    );
    border-radius:22px;
    padding:26px;
    box-shadow:
        0 0 28px rgba(120,140,255,0.25),
        inset 0 0 40px rgba(255,255,255,0.03);
    ">

<!-- LEFT CONTENT -->
<div style="flex:2;">
<!-- YEAR -->
    <div style="
        position:absolute;
        top:8px;
        right:45px;
        font-family: Orbitron;
        color:#b388ff;
        font-size:14px;">
        {date}
    </div>
<!-- TITLE -->
<div style="
    font-family: 'Orbitron';
    font-size:26px;
    text-align:center;
    margin-bottom:10px;
    text-shadow: 0 0 10px rgba(173,216,230,0.6);
">
    {title}
</div>

<!-- DISCOVERER ROW -->
<div style="display:flex; align-items:center; gap:16px; margin-bottom:12px;">
    <img src="data:image/png;base64,{discoverer_img}" 
        style="
            width:144px;
            height:144px;
            border-radius:50%;
            box-shadow:0 0 12px rgba(150,120,255,0.6);
        ">
    <div style="font-family: Rajdhani;">
        <div style="color:#aaa; font-size:14px;">Discovered by</div>
        <div style="font-size:18px; color:#e6d9ff;">
            <b>{discoverer_name}</b>
        </div>
    </div>
</div>

<!-- DESCRIPTION -->
<div style="
    font-family: Rajdhani;
    font-size:16px;
    line-height:1.6;
    color:#dcdcff;
">
    {description}
</div>

</div>

<!-- RIGHT IMAGE -->
<div style="flex:1; text-align:center;">
    <img src="data:image/png;base64,{discovery_img}" 
        style="
            width:100%;
            max-width:400px;
            border-radius:14px;
            box-shadow:0 0 16px rgba(120,140,255,0.5);
        ">
</div>

</div>

        """, unsafe_allow_html=True)

def set_bg_jpg(path):
    with open(path, "rb") as f:
        data = base64.b64encode(f.read()).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/jpg;base64,{data}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )
set_bg_jpg("bg.jpg")


if not st.session_state["enter"]:
    with st.container(border=False, horizontal_alignment="center"):
        st.markdown(
        """
        <style>
        /* Full page flex container */
        .center-container {
            display: flex;
            flex-direction: column;
            justify-content: center; /* vertical alignment */
            align-items: center;     /* horizontal alignment */
            height: 40vh;            /* almost full screen height */
            position: relative;
        }

        .title-box {
            display: inline-block;
            padding: 14px 32px;
            border-radius: 18px;
            background: rgba(0, 0, 0, 0.65);
            backdrop-filter: blur(4px);
            -webkit-backdrop-filter: blur(4px);
            position: relative;
            z-index: 2;
            text-align: center;
        }

        .title-text {
            font-family: "Great Vibes", cursive;
            font-size: 2.8rem;
            font-weight: 400;
            color: #d8b4fe;
            text-shadow: 0 0 15px rgba(216, 180, 254, 0.8), 
                        0 0 30px rgba(216, 180, 254, 0.6); /* stronger glow */
            position: relative;
            z-index: 2;
        }

        /* Sparkle animation for floating stars */
        @keyframes sparkle {
            0%, 100% { opacity: 0.5; transform: translateY(0px) scale(1); }
            50% { opacity: 1; transform: translateY(-8px) scale(1.3); }
        }

        .sparkle {
            position: absolute;
            width: 8px;
            height: 8px;
            background: #ffffff;
            border-radius: 50%;
            opacity: 0.5;
            animation: sparkle 1.5s infinite ease-in-out;
            box-shadow: 0 0 10px #fff, 0 0 20px #fff; /* make them brighter */
        }

        .sparkle:nth-child(1) { top: 10%; left: 15%; animation-delay: 0s; }
        .sparkle:nth-child(2) { top: 20%; left: 70%; animation-delay: 0.3s; }
        .sparkle:nth-child(3) { top: 50%; left: 40%; animation-delay: 0.6s; }
        .sparkle:nth-child(4) { top: 80%; left: 60%; animation-delay: 0.9s; }
        .sparkle:nth-child(5) { top: 30%; left: 85%; animation-delay: 1.2s; }

        /* Animate the ✨ emojis */
        @keyframes emoji-sparkle {
            0%, 100% { transform: scale(1) rotate(0deg); opacity: 0.7; }
            50% { transform: scale(1.4) rotate(20deg); opacity: 1; }
        }

        .stars {
            font-size: 2.6rem;
            margin: 0 6px;
            animation: emoji-sparkle 1.2s infinite ease-in-out;
            display: inline-block;
        }

        /* Button styling */
        div[data-testid="stButton"] > button {
            padding: 0.75rem 2rem;
            border-radius: 16px;
            font-size: 1.15rem;
            background: linear-gradient(135deg, #9d4edd, #6b21a8); /* purple gradient */
            color: #ffffff;
            border: none;
            box-shadow: 0 4px 8px rgba(0, 0, 0, 0.3);
            transition: all 0.2s ease-in-out;
            margin-top: 2rem;
        }

        div[data-testid="stButton"] > button:hover {
            transform: scale(1.05);
            background: linear-gradient(135deg, #b06ce6, #7b2cbf);
        }
        </style>

        <div class="center-container">
            <div class="sparkle"></div>
            <div class="sparkle"></div>
            <div class="sparkle"></div>
            <div class="sparkle"></div>
            <div class="sparkle"></div>

        <div class="title-box">
            <span class="stars">✨</span>
            <span class="title-text">Antariksh Diaries</span>
            <span class="stars">✨</span>
        </div>
        </div>
        """,
        unsafe_allow_html=True
        )

        # Place the Streamlit button
        if st.button("Let's Explore! 🌌"):
            st.session_state["enter"] = True
            st.rerun()


if st.session_state["enter"]:
    run_rocket_loader("rocket.json", total_time=3.0, height=300, speed=1.0, key="astro_loader")
    logo = img_to_base64("logo.png")
    st.markdown(
    f"""
    <style>
    .top-bar {{
        display: flex;
        align-items: center;
        justify-content: center;
        margin-bottom: 12px;
    }}

    .logo-box {{
        display: flex;
        align-items: center;
        gap: 10px;
    }}

    .logo-box img {{
        height: 100px;
        filter: drop-shadow(0 0 10px rgba(179,136,255,0.7));
    }}

    .logo-text {{
        font-family: Orbitron;
        font-size: 16px;
        color: #e9d5ff;
        letter-spacing: 1px;
    }}
    </style>

    <div class="top-bar">
        <div class="logo-box">
            <img src="data:image/png;base64,{logo}">
        </div>
    </div>
    """,
    unsafe_allow_html=True
    )

    selected = option_menu(
        menu_title=None,
        options=["Milestones", "Discoveries", "Events"],
        icons=["flag", "lightbulb", "calendar-event"],
        orientation="horizontal",
        styles={
            "container": {"padding": "0!important", "background-color": "#000000"},
            "icon": {"color": "#d4d4d4", "font-size": "20px"},
            "nav-link": {
                "font-size": "16px",
                "text-align": "center",
                "margin": "0px",
                "--hover-color": "#6b21a8",
            },
            "nav-link-selected": {"background-color": "#9d4edd"},
        },
    )
    if selected == "Milestones":
        milestones = [
            {
                "year": "16 July 1969",
                "mission": "Apollo 11",
                "mission_type": "Manned Lunar Lander",
                "agency": "NASA",
                "flag": img_to_base64("america.jpg"),
                "description": "The mission comprises of three astronauts: Neil Armstrong, Buzz Aldrin, and Michael Collins, stepping on the lunar soil and comming back to Earth safely.",
                "img1": img_to_base64("apollo_11_astronauts.png"),
                "img2": img_to_base64("apollo_11_lander.jpg")
            },
            {
                "year": "23 August 2023",
                "mission": "Chandrayaan-3",
                "mission_type": "Unmanned Lunar Lander and Rover",
                "agency": "ISRO",
                "flag": img_to_base64("india.png"),
                "description": "The mission was the first to successfully land near Moon's south pole and deploy a rover to explore the uncharted region on the lunar surface.",
                "img1": img_to_base64("chand_lander.jpg"),
                "img2": img_to_base64("chand_rover.jpg")
            },
             {
                "year": "24 September 2014",
                "mission": "Mangalyaan",
                "mission_type": "Unmanned Orbiter",
                "agency": "ISRO",
                "flag": img_to_base64("india.png"),
                "description": "With this mission, India became the first Asian nation to reach Martian orbit and the first nation in the world to do so in its very first attempt.",
                "img1": img_to_base64("mom_orbiter.jpg"),
                "img2": img_to_base64("mom_mars.jpg")
            },
             {
                "year": "1 July 2004",
                "mission": "Cassini-Huygens",
                "mission_type": "Unmanned Orbiter",
                "agency": "NASA",
                "flag": img_to_base64("america.jpg"),
                "description": "This mission was a collaboration between NASA, ESA, and ASI to study Saturn and its system, including its rings and moons.",
                "img1": img_to_base64("casini.jpeg"),
                "img2": img_to_base64("cassini_saturn.jpg")
            },
             {
                "year": "24 January 2022",
                "mission": "James Webb Space Telescope",
                "mission_type": "Unmanned Orbiter",
                "agency": "NASA",
                "flag": img_to_base64("america.jpg"),
                "description": "The James Webb Space Telescope is a large infrared space telescope designed to study the universe in the infrared spectrum.",
                "img1": img_to_base64("jwst.jpg"),
                "img2": img_to_base64("jwst_space.webp")
            }
        ]

        total = len(milestones)
        idx = st.session_state.milestone_index

        col1, col2, col3 = st.columns([1, 6, 1])

        with col1:
            if st.button("⬅", key="milestone_prev"):
                st.session_state.milestone_index = (idx - 1) % total
                st.rerun()

        with col3:
            if st.button("➡", key="milestone_next"):
                st.session_state.milestone_index = (idx + 1) % total
                st.rerun()
        # ---- Progress dots ----
        total = len(milestones)
        current = st.session_state.milestone_index

        dots_html = ""
        for i in range(total):
            if i == current:
                dots_html += "<span class='dot active'></span>"
            else:
                dots_html += "<span class='dot'></span>"
        st.markdown(
            f"""
            <style>
            .dots {{
                display: flex;
                justify-content: center;
                margin-bottom: 12px;
            }}
            .dot {{
                height: 8px;
                width: 8px;
                margin: 0 6px;
                background: #555;
                border-radius: 50%;
                display: inline-block;
                transition: all 0.3s ease;
            }}
            .dot.active {{
                background: #b388ff;
                box-shadow: 0 0 10px rgba(179,136,255,0.8);
                transform: scale(1.4);
            }}
            </style>

            <div class="dots">
                {dots_html}
            </div>
            """,
            unsafe_allow_html=True
        )

        current = milestones[st.session_state.milestone_index]

        render_milestone_card(
            mission_name=current["mission"],
            mission_type=current["mission_type"],
            agency=current["agency"],
            year=current["year"],
            description=current["description"],
            img1=current["img1"],
            img2=current["img2"],
            flag=current["flag"]
        )
    elif selected == "Discoveries":
        discoveries = [
        {
        "title": "Discovery of Jupiter's Moons",
        "date": "7 January 1610",
        "discoverer": "Galileo Galilei",
        "img": "galileo.webp",
        "discovery_img": "jupiter_moons.jpg",
        "description": "Galileo Galilei discovered four major moons of Jupiter: Io, Europa, Ganymede, and Callisto."
        },
        {
        "title": "Discovery of Pluto",
        "date": "18 February 1930",
        "discoverer": "Clyde Tombaugh",
        "img": "tombaugh.jpg",
        "discovery_img": "pluto.jpg",
        "description": "Clyde Tombaugh discovered Pluto, a dwarf planet in the outer solar system."
        },
        {
        "title": "Discovery of Pulsars",
        "date": "28 November 1967",
        "discoverer": "Jocelyn Bell Burnell",
        "img": "burnell.jpg",
        "discovery_img": "pulsar.jpg",
        "description": "Jocelyn Bell Burnell discovered pulsars, rapidly rotating neutron stars that emit regular pulses of radio waves."
        },
        {
        "title": "Discovery of Planetary motion",
        "date": "1609 and 1619",
        "discoverer": "Johannes Kepler",
        "img": "kepler.jpg",
        "discovery_img": "orbit.webp",
        "description": "Johannes Kepler discovered the laws of planetary motion, which describe how planets orbit the Sun."
        },
        {
        "title": "Discovery of Planetary motion",
        "date": "1609 and 1619",
        "discoverer": "Johannes Kepler",
        "img": "kepler.jpg",
        "discovery_img": "orbit.webp",
        "description": "Johannes Kepler discovered the laws of planetary motion, which describe how planets orbit the Sun."
        },
        {
        "title": "Discovery of Proxima Centauri",
        "date": "12 October 1915",
        "discoverer": "Robert Innes",
        "img": "innes.jpg",
        "discovery_img": "proxima.jpg",
        "description": "Robert Innes discovered Proxima Centauri, the closest star to our solar system."
        }
        ]

        total = len(discoveries)
        idx = st.session_state.discovery_index

        col1, col2, col3 = st.columns([1, 6, 1])

        with col1:
            if st.button("⬅", key="disc_prev"):
                st.session_state.discovery_index = (idx - 1) % total
                st.rerun()

        with col3:
            if st.button("➡", key="disc_next"):
                st.session_state.discovery_index = (idx + 1) % total
                st.rerun()
        # ---- Progress dots ----
        total = len(discoveries)
        current = st.session_state.discovery_index

        dots_html = ""
        for i in range(total):
            if i == current:
                dots_html += "<span class='dot active'></span>"
            else:
                dots_html += "<span class='dot'></span>"

        st.markdown(
            f"""
            <style>
            .dots {{
                display: flex;
                justify-content: center;
                margin-bottom: 12px;
            }}
            .dot {{
                height: 8px;
                width: 8px;
                margin: 0 6px;
                background: #555;
                border-radius: 50%;
                display: inline-block;
                transition: all 0.3s ease;
            }}
            .dot.active {{
                background: #b388ff;
                box-shadow: 0 0 10px rgba(179,136,255,0.8);
                transform: scale(1.4);
            }}
            </style>

            <div class="dots">
                {dots_html}
            </div>
            """,
            unsafe_allow_html=True
        )

        current = discoveries[st.session_state.discovery_index]

        render_discovery_card(
            title=current["title"],
            date=current["date"],
            discoverer_name=current["discoverer"],
            discoverer_img=img_to_base64(current["img"]),
            discovery_img=img_to_base64(current["discovery_img"]),
            description=current["description"]
        )
    elif selected == "Events":

        events = {
    "January": [
        {
            "name": "The Wolf Moon",
            "date": "3rd",
            "description":"The first full moon of the year, known as the Wolf Moon, is often associated with howling wolves.",
            "bg_img": img_to_base64("full_moon.jpg")
        },
        {
            "name": "Quadrantids Meteor Shower",
            "date": "3rd and 4th",
            "description":"The Quadrantids meteor shower is one of the most active annual meteor showers visible over the Northern Hemisphere.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
        {
            "name": "Jupiter at Opposition",
            "date": "10th ",
            "description":"Jupiter is at opposition, making it visible all night long.",
            "bg_img": img_to_base64("jupiter.jpg")
        },
        {
            "name": "New Moon",
            "date": "18th ",
            "description":"The first New Moon of the year occurs, marking the beginning of a new lunar cycle.",
            "bg_img": img_to_base64("new_moon.avif")
        }
    ],
    "February": [
        {
            "name": "Snow Moon",
            "date": "1st ",
            "description":"The full moon in February is called the Snow Moon, symbolizing the heavy snowfall typical of this month.",
            "bg_img": img_to_base64("full_moon.jpg")
        },
        {
            "name": "Annual Solar Eclipse",
            "date": "17th ",
            "description":"The first solar eclipse of the year occurs, visible from parts of Southern Indian Ocean and Antarctica",
            "bg_img": img_to_base64("solar_eclipse.webp")
        },
        {
            "name": "Mercury at Greatest Eastern Elongation",
            "date": "19th ",
            "description":"Mercury reaches its greatest eastern elongation, making it visible in the evening sky.",
            "bg_img": img_to_base64("mercury.jpg")
        },
        {
            "name": "Planet Parade",
            "date": "28th ",
            "description":"The planetary alignment of Mercury, Venus, Jupiter, Saturn, Uranus and Neptune occurs, that marks a spectacular sight in the pre-dawn sky.",
            "bg_img": img_to_base64("planetary_alignment.jpg")
        }
    ],
    "March": [
        {
            "name": "Total Lunar Eclipse",
            "date": "2nd and 3rd ",
            "description":"The first total lunar eclipse of the year occurs, visible from parts of Asia and North America.",
            "bg_img": img_to_base64("lunar_eclipse.jpg")
        },
        {
            "name": "Venus-Saturn Conjunction",
            "date": "8th ",
            "description":"Venus and Saturn appear very close together(about 1 degree) in the evening sky.",
            "bg_img": img_to_base64("venus_saturn.jpg")
        },
        {
            "name": "New Moon",
            "date": "19th ",
            "description":"The New Moon of March occurs, best night for stargazing.",
            "bg_img": img_to_base64("new_moon.avif")
        }
    ],


    "April": [
        {
            "name": "Pink Moon",
            "date": "2nd ",
            "description": "April's full moon is known as the Pink Moon, symbolizing the blooming of pink wildflowers.",
            "bg_img": img_to_base64("full_moon.jpg")
        },
        {
            "name": "Mercury at Greatest Western Elongation",
            "date": "3rd ",
            "description": "Mercury reaches its greatest western elongation, making it visible in the morning sky.",
            "bg_img": img_to_base64("mercury.jpg")
        },
        {
            "name": "Earthshine Mornings",
            "date": "13th and 14th",
            "description": "Earthshine is visible in the morning sky, caused by sunlight reflecting off Earth's surface.Thus, the unlit portion of the Moon is faintly illuminated.",
            "bg_img": img_to_base64("earthshine.jpg")
        },
        {
            "name": "New Moon",
            "date": "17th ",
            "description": "The New Moon of April occurs, best night for stargazing.",
            "bg_img": img_to_base64("new_moon.avif")
        },
        {
            "name": "Earthshine Nights",
            "date": "20th and 21st ",
            "description": "Earthshine is visible in the night sky, caused by sunlight reflecting off Earth's surface.",
            "bg_img": img_to_base64("earthshine.jpg")
        },
        {
            "name": "Lyrid Meteor Shower",
            "date": "20th and 21st ",
            "description": "Meteors from the Lyrid meteor shower are visible. Moon will be slightly lit, thus, posing minimum interference.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        }

    ],
    "May": [
        {
            "name": "Flower Moon",
            "date": "1st ",
            "description": "The full moon in May is called the Flower Moon, symbolizing the blooming of flowers in the Northern Hemisphere.",
            "bg_img": img_to_base64("full_moon.jpg")
        },
        {
            "name": "Eta Aquarid Meteor Shower",
            "date": "5th and 6th ",
            "description": "Meteor shower originating from constellation Aquarius. The moon will brighten the sky, thus, making it difficult to spot meteors from this shower",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
        {
            "name": "Earthshine Mornings",
            "date": "12th and 13th ",
            "description": "Earthshine is visible in the morning sky, caused by sunlight reflecting off Earth's surface.",
            "bg_img": img_to_base64("earthshine.jpg")
        },
        {
            "name": "Super New Moon",
            "date": "16th ",
            "description": "The New Moon of May being at Perigee(closest point to Earth).",
            "bg_img": img_to_base64("new_moon.avif")
        },
        {
            "name": "Earthshine Nights",
            "date": "19th and 20th ",
            "description": "Earthshine is visible in the night sky, caused by sunlight reflecting off Earth's surface.",
            "bg_img": img_to_base64("earthshine.jpg")
        },
        {
            "name": "Micro Blue Moon",
            "date": "31st ",
            "description": "Moon is at the Apogee(farthest point to Earth) and second full moon in May, thus called Blue.",
            "bg_img": img_to_base64("full_moon.jpg")
        }

    ],
    "June": [
        {
            "name": "Venus Jupiter Conjunction",
            "date": "9th ",
            "description": "Venus and Jupiter appear very close together in the evening sky.",
            "bg_img": img_to_base64("venus_jupiter.jpg")
        },
        {
            "name": "Super New Moon",
            "date": "15th ",
            "description": "The New Moon of June is at Perigee(closest point to Earth). The second and the last Super New Moon of the year.",
            "bg_img": img_to_base64("new_moon.avif")
        },
        {
            "name": "Mercury at Greatest Eastern Elongation",
            "date": "15th ",
            "description": "Mercury reaches its greatest eastern elongation, making it visible in the evening sky.",
            "bg_img": img_to_base64("mercury.jpg")
        },
        {
            "name": "Micro Strawberry Moon",
            "date": "29th ",
            "description": "The full moon in June is called the Strawberry Moon, symbolizing the ripening of strawberries in the Northern Hemisphere. Being at Apogee(farthest point to Earth), it's called Micro.",
            "bg_img": img_to_base64("full_moon.jpg")
        }
    ],
   
    "July": [
        {
            "name": "New Moon",
            "date": "14th",
            "description": "The new moon of July but monsoon clouds can pose a challenge for stargazers.",
            "bg_img": img_to_base64("new_moon.avif")
        },
        {
            "name": "Delta Aquarid Meteor Shower",
            "date": "28th and 29th",
            "description": "The meteors orignating from delta Aquarids, but, moon phase is near to full moon, thus, it becomes extremely difficult to spot meteors from this shower.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
         {
            "name": "Buck Moon",
            "date": "29th",
            "description": "The full moon in July is called the Buck Moon, symbolizing the growth of antlers on bucks in the Northern Hemisphere.",
            "bg_img": img_to_base64("full_moon.jpg")
        }
    ],
    "August": [
         {
            "name": "Mercury at Greatest Western Elongation",
            "date": "2nd",
            "description": "Mercury reaches its greatest western elongation, making it visible in the morning sky.",
            "bg_img": img_to_base64("mercury.jpg")
        },
        {
            "name": "Total Solar Eclipse",
            "date": "12th",
            "description": "A total solar eclipse occurs when the Moon completely blocks the Sun's disk, casting a shadow on Earth. Best viewing locations are Iceland, Greenland and Spain",
            "bg_img": img_to_base64("solar_eclipse.webp")
        },
        {
            "name": "Perseid Meteor Shower",
            "date": "13th",
            "description": "The Perseid meteor shower is one of the most spectacular annual meteor showers, with meteors appearing to radiate from the constellation Perseus. Its in the New Moon phase, thus, we have an excellent opportunity to observer meteors from this shower.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
        {
            "name": "Venus at Greatest Eastern Elongation",
            "date": "15th",
            "description": "Venus reaches its greatest eastern elongation, making it visible in the evening sky.",
            "bg_img": img_to_base64("venus.webp")
        },
        {
            "name": "Sturgeon Moon",
            "date": "28th",
            "description": "The full moon in July is called the Sturgeon Moon, symbolizing the abundance of sturgeon fish in the Northern Hemisphere.",
            "bg_img": img_to_base64("full_moon.jpg")
        },
        {
            "name": "Partial Lunar Eclipse",
            "date": "28th",
            "description": "A partial lunar eclipse occurs when the Moon passes through a partial shadow(penumbra) cast by Earth. It is visible from the parts of Europe, Asia, Africa, North America and South America.",
            "bg_img": img_to_base64("lunar_eclipse.jpg")
        }

    ],
    "September": [
         {
            "name": "New Moon",
            "date": "11th",
            "description": "The new moon of September, providing a dark sky for stargazing.",
            "bg_img": img_to_base64("new_moon.avif")
        },
        {
            "name": "Neptune at Opposition",
            "date": "25th",
            "description": "Neptune is at opposition, making it visible all night long.",
            "bg_img": img_to_base64("neptune.jpg")
        },
        {
            "name": "Harvest Moon",
            "date": "26th",
            "description": "The full moon in September is called the Harvest Moon, symbolizing the time of year when crops are harvested in the Northern Hemisphere.",
            "bg_img": img_to_base64("full_moon.jpg")
        }
     ],
     "October": [
          {
            "name": "Saturn at Opposition",
            "date": "4th",
            "description": "Saturn is at opposition, making it visible all night long.",
            "bg_img": img_to_base64("saturn.jpg")
        },
         {
            "name": "Draconid Meteor Shower",
            "date": "7th",
            "description": "The Draconid meteor shower is an annual meteor shower that radiates from the constellation Draco. ",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
         {
            "name": "New Moon",
            "date": "10th",
            "description": "The new moon of October, providing a dark sky for stargazing.",
            "bg_img": img_to_base64("new_moon.avif")
        },
         {
            "name": "Mercury at Greatest Eastern Elongation",
            "date": "16th",
            "description": "Mercury reaches its greatest eastern elongation, making it visible in the evening sky.",
            "bg_img": img_to_base64("mercury.jpg")
        },
         {
            "name": "Orionid Meteor Shower",
            "date": "21st and 22nd",
            "description": "The Orionid meteor shower is an annual meteor shower that radiates from the constellation Orion.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
         {
            "name": "Hunters Moon",
            "date": "26th",
            "description": "The full moon in October is called the Hunters Moon, symbolizing the time of year when hunters prepare for winter.",
            "bg_img": img_to_base64("full_moon.jpg")
        }
     ],
     "November": [
         {
            "name": "Taurid Meteor Shower",
            "date": "4th and 5th",
            "description": "The Taurid meteor shower is an annual meteor shower that radiates from the constellation Taurus.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
        {
            "name": "New Moon",
            "date": "9th",
            "description": "The new moon of November, providing a dark sky for stargazing.",
            "bg_img": img_to_base64("new_moon.avif")
        },
        {
            "name": "Leonid Meteor Shower",
            "date": "17th and 18th",
            "description": "The Leonid meteor shower is an annual meteor shower that radiates from the constellation Leo. Moon will be near to half, thus, it can cause some interference in spotting meteors from this shower.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
        {
            "name": "Mercury at Greatest Western Elongation",
            "date": "20th",
            "description": "Mercury reaches its greatest western elongation, making it visible in the morning sky.",
            "bg_img": img_to_base64("mercury.jpg")
        },
        {
            "name": "Beaver Moon(super moon)",
            "date": "24th",
            "description": "The full moon in October is called the Beaver Moon, symbolizing the time of year when beavers prepare for winter.",
            "bg_img": img_to_base64("full_moon.jpg")
        },
        {
            "name": "Uranus at Opposition",
            "date": "25th",
            "description": "Uranus is at opposition, making it visible all night long. But, moon will be near to full, thus, it can cause interference in spotting Uranus.",
            "bg_img": img_to_base64("uranus.jpg")
        },
     ],
     "December":[
         {
            "name": "New Moon",
            "date": "9th",
            "description": "The new moon of December, providing a dark sky for stargazing.",
            "bg_img": img_to_base64("new_moon.avif")
        },
        {
            "name": "Geminid Meteor Shower",
            "date": "13th and 14th",
            "description": "The Geminid meteor shower is an annual meteor shower that radiates from the constellation Gemini. The moon will be slightly lit and will set before the shower's peak visibility, thus, providing an excellent opportunity to observe meteors from this shower.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
        {
            "name": "Ursid Meteor Shower",
            "date": "21st and 22nd",
            "description": "The Ursid meteor shower is an annual meteor shower that radiates from the constellation Ursa Minor. The bright full moon may interfere with the visibility of the meteors from this shower.",
            "bg_img": img_to_base64("meteor_shower.jpg")
        },
        {
            "name": "Cold Moon",
            "date": "23rd",
            "description": "The full moon in December is called the Cold Moon, symbolizing the time of year when the cold winter weather sets in.",
            "bg_img": img_to_base64("full_moon.jpg")
        },
     ]

}


        st.markdown("""
                <style>
                .timeline-wrapper {
                    max-width: 900px;
                    margin: 30px auto;
                    position: relative;
                }

                .timeline-line {
                    position: absolute;
                    left: 50%;
                    top: 0;
                    bottom: 0;

                    width: 3px;
                    background: linear-gradient(#b388ff, #7c3aed);
                    transform: translateX(-50%);

                    z-index: 1; /* below labels */
                }


                /* MONTH HEADER */
                .month-label {
    position: relative;
    left: 50%;
    transform: translateX(-50%);

    z-index: 5;

    display: inline-block;
    padding: 4px 14px;

    font-family: Orbitron;
    font-size: 18px;
    color: #d8b4fe;

    background: radial-gradient(
        ellipse at center,
        rgba(0, 0, 0, 0.75) 0%,
        rgba(0, 0, 0, 0.55) 55%,
        rgba(0, 0, 0, 0.0) 75%
    );

    border-radius: 999px;
    text-shadow: 0 0 14px rgba(216,180,254,0.9);

    margin: 13px 0 10px;
}



                /* EVENT */
                .event {
                    position: relative;
                    width: 50%;
                    padding: 0px 20px; /* 🔽 reduced spacing */
                    margin: 2px 0;       /* 🔽 add tight vertical margin */
                    box-sizing: border-box;
                }

                .event.left { left: 0; text-align: right; }
                .event.right { left: 50%; text-align: left; }

                .dot {
                    position: absolute;
                    top: 10px;
                    width: 14px;
                    height: 14px;
                    background: #b388ff;
                    border-radius: 50%;
                    box-shadow: 0 0 12px rgba(179,136,255,0.9);
                    transition: all 0.35s ease;
                }

                .event.left .dot { right: -7px; }
                .event.right .dot { left: -7px; }

                /* IDLE TITLE (always visible) */
                .event-title {
                    font-family: Rajdhani;
                    font-size: 15px;
                    color: #dcdcff;
                    opacity: 0.85;
                    transition: opacity 0.3s ease;
                }

                /* EXPAND CARD */
                .card {
                    margin-top: 6px;

                    background-size: cover;
                    background-position: center;
                    background-repeat: no-repeat;

                    border-radius: 18px;
                    padding: 0 18px;          /* 🔽 vertical padding removed */
                    max-height: 0;            /* 🔥 collapse height */
                    overflow: hidden;

                    opacity: 0;
                    transform: scale(0.96);

                    transition:
                        max-height 0.45s ease,
                        opacity 0.3s ease,
                        transform 0.35s ease;

                    box-shadow:
                        0 0 26px rgba(157,78,221,0.35),
                        inset 0 0 60px rgba(0,0,0,0.75);

                    position: relative;
                }


                .card::before {
                    content: "";
                    position: absolute;
                    inset: 0;

                    background: linear-gradient(
                        90deg,
                        rgba(0,0,0,0.15) 0%,
                        rgba(0,0,0,0.45) 45%,
                        rgba(0,0,0,0.75) 100%
                    );

                    border-radius: 18px;
                }
                

                .card-content {
                    position: relative;
                    z-index: 1;
                    font-family: Rajdhani;
                }

                .event:hover .card {
                    opacity: 1;
                    transform: scale(1);
                    max-height: 160px;   /* 🔽 controls expansion height */
                    padding: 18px;
                }


                .event:hover .dot {
                    transform: scale(1.6);
                    box-shadow: 0 0 22px rgba(179,136,255,1);
                }

                .event:hover .event-title {
                    opacity: 0.4;
                }
                </style>
                """, unsafe_allow_html=True)


        timeline_html = '<div class="timeline-wrapper"><div class="timeline-line"></div>'

        side_toggle = 0
        st.markdown("""
            <style>
            .astro-heading {
                text-align: center;
                margin: 28px 0 36px;

                font-family: Orbitron;
                font-size: 23px;
                letter-spacing: 1.5px;

                color: #e9d5ff;

            }

            .astro-heading span {
                font-size: 23px;
                margin-left: 8px;
                filter: drop-shadow(0 0 12px rgba(216,180,254,0.9));
            }
            </style>

            <div class="astro-heading">
                Astronomical Calendar 2026
                <span>📅</span>
            </div>
            """, unsafe_allow_html=True)

        for month, events in events.items():
            timeline_html += f'<div class="month-label">{month}</div>'

            for event in events:
                side = "left" if side_toggle % 2 == 0 else "right"
                side_toggle += 1

                timeline_html += f"""
                    <div class="event {side}">
                    <div class="dot"></div>
                    <div class="event-title">
                        {event["name"]}
                    </div>
                    <div class="card"
                        style="background-image:url('data:image/png;base64,{event["bg_img"]}')">
                        <div class="card-content">
                            <h4 style="color:#b388ff;font-family:Orbitron;font-size:13px;">
                                {month} {event["date"]}
                            </h4>
                            <p>{event["description"]}</p>
                        </div>
                    </div>
                    </div>"""

        timeline_html += "</div>"

        st.markdown(timeline_html, unsafe_allow_html=True)












    
