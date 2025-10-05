import streamlit as st

st.set_page_config(layout='centered')

st.header("NASA Space Apps Challenge 🚀 Botucatu-SP 1st edition")

st.subheader("About the Event")

st.write(
    "The NASA Space Apps Challenge is the world’s largest hackathon, bringing together innovators from across the globe to create solutions for real-world challenges using open data from NASA and its partner agencies. "
    "The event explores areas such as Earth and space science, technology, and innovation. Held annually, it welcomes participants of all ages and skill levels — uniting people through collaboration, creativity, and science."
)

st.subheader("Who We Are")

st.write(
    "We are *Ferroada Espacial* — a multidisciplinary team passionate about innovation and driven by the mission to solve real-world challenges. "
    "Our purpose is to transform NASA’s complex datasets into accessible, impactful, and — above all — human-centered solutions. "
    "Our work connects sustainability, agriculture, data science, education, and game development. "
    "We believe that the best way to raise environmental awareness is by letting people experience it interactively. "
    "Our team combines expertise in UX/UI Design, Programming, Data Analysis, Strategic Thinking, Entrepreneurship, and Creativity. "
    "Above all, our greatest strength is our *determination* and passion to turn ambitious ideas into tangible impact."
)

st.subheader("About the Challenge")

st.write(
    "The agricultural community faces the challenge of integrating technology and data to enhance sustainable farming. "
    "By simulating key agricultural activities — such as irrigation, fertilization, and pollination — using NASA’s satellite data, "
    "we can deepen understanding of how environmental conditions affect productivity. "
    "Our challenge was to design an interactive educational game that uses real NASA datasets to simulate environmental changes and teach players how data supports sustainability. *(Earth Science Division)*"
)

st.subheader("What We Built")

st.image("game_print.png")

st.write(
    "We developed **EcoBee**, an educational simulation game that combines environmental science, data analysis, and gameplay. "
    "The project is structured in three connected parts: a satellite data app, a monitoring dashboard, and the interactive game itself. "
    "The data app collects NASA satellite information — including vegetation, temperature, and soil moisture — which directly influences the conditions inside the game. "
    "The dashboard visualizes metrics about player performance and environmental behavior. "
    "Finally, the game lets players take the role of beekeepers managing hives, making strategic moves, and adapting to seasonal changes — all based on real NASA data."
)

st.subheader("Our Links")

# --- GAME SECTION ---
with st.expander(label="🎮 Our Game"):
    with st.container():
        col1, col2 = st.columns(2)
        with col1:
            st.image("game_print.png", caption="Main EcoBee game board showing hives across diverse landscapes.")
        with col2:
            st.image("winning_screen.png", caption="Winning screen displaying final eco-points and honey totals.")

        col3, col4 = st.columns(2)
        with col3:
            st.image("card.png", caption="Example of in-game bonus cards that improve hive performance.")
        with col4:
            st.image("market.png", caption="Marketplace where players spend coins to purchase upgrades and items.")

    st.write(
        "**EcoBee** is a strategic simulation game where players act as beekeepers managing hives across different terrains. "
        "Each round represents a season with unique climate conditions derived from NASA satellite data. "
        "Players earn honey and eco-points based on crop type, vegetation, and weather — making every decision matter. "
        "The images above show core gameplay moments: hive placement, victory screen, bonus cards, and the in-game market."
    )

# --- VIDEO SECTION ---
with st.expander(label="🎥 Our Video Presentation"):
    st.video("https://www.youtube.com/watch?v=wza9-Bva2b0&t=39s")
    st.write(
        "Our presentation video showcases how **EcoBee** transforms NASA satellite data into an engaging educational experience. "
        "It demonstrates gameplay progression, seasonal changes, and how environmental variables impact hive performance and honey yield."
    )

# --- MEASUREMENT APP SECTION ---
with st.expander(label="🛰️ Our Measurement App"):
    st.image("geopoints.png", caption="Satellite data interface used to collect environmental variables for the game.")
    st.write(
        "The **EcoBee Data App** collects and visualizes real satellite information from NASA sources such as MODIS and SMAP. "
        "Users can select a location and time period to access data on vegetation index (NDVI), temperature, and soil moisture. "
        "These parameters are integrated directly into the game to create realistic environmental conditions and gameplay variability."
    )
    st.link_button("🌍 Try the app", "https://spacepoints-dqjtckngx9yoti6k7appukb.streamlit.app/")

# --- DASHBOARD SECTION ---
with st.expander(label="📊 Our Game Metrics Dashboard"):
    st.image("dashboards.png", caption="EcoBee dashboard showing player statistics and performance analytics.")
    st.write(
        "The **EcoBee Dashboard** compiles and visualizes gameplay data to track player progress and learning outcomes. "
        "It shows averages of eco-points, honey collected, number of rounds played, and performance trends over time. "
        "It also highlights which crops and environments led to better results, helping players understand how real environmental data shapes sustainable decisions. "
        "The image above shows an overview of player analytics and insights derived from game sessions."
    )
