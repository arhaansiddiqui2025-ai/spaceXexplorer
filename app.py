
import streamlit as st
import random

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Science Explorer",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM DESIGN
# ----------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: linear-gradient(145deg, #07111f, #101d32);
    color: #f1f5f9;
}

section[data-testid="stSidebar"] {
    background: #0b1728;
    border-right: 1px solid #26364d;
}

section[data-testid="stSidebar"] * {
    color: #e2e8f0;
}

.hero {
    background: linear-gradient(120deg, #123c62, #126b79);
    padding: 38px;
    border-radius: 22px;
    margin-bottom: 25px;
    border: 1px solid #347a91;
}

.hero h1 {
    font-size: 43px;
    font-weight: 800;
    color: white;
    margin-bottom: 8px;
}

.hero p {
    font-size: 17px;
    color: #d5edf4;
}

.science-card {
    background: #13243a;
    border: 1px solid #2b405b;
    padding: 22px;
    border-radius: 17px;
    min-height: 145px;
    margin-bottom: 12px;
}

.science-card h3 {
    color: #67d5df;
}

.science-card p {
    color: #d3deea;
}

.section-title {
    color: #69d8e6;
    font-weight: 800;
    font-size: 27px;
}

.fact {
    background: #16334a;
    border-left: 5px solid #40c5d3;
    padding: 18px;
    border-radius: 10px;
    margin: 12px 0;
}

.stButton button {
    border-radius: 10px;
    font-weight: 600;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ----------------------------------
# DATA
# ----------------------------------

planets = {
    "Mercury": {
        "emoji": "☿️",
        "type": "Terrestrial planet",
        "distance": "57.9 million km",
        "day": "59 Earth days",
        "year": "88 Earth days",
        "description": "Mercury is the closest planet to the Sun. It is also the smallest planet in our solar system.",
        "fact": "Mercury has extreme temperature differences."
    },
    "Venus": {
        "emoji": "♀️",
        "type": "Terrestrial planet",
        "distance": "108.2 million km",
        "day": "243 Earth days",
        "year": "225 Earth days",
        "description": "Venus is the hottest planet in our solar system because of its thick atmosphere.",
        "fact": "Venus rotates in the opposite direction to most planets."
    },
    "Earth": {
        "emoji": "🌍",
        "type": "Terrestrial planet",
        "distance": "149.6 million km",
        "day": "24 hours",
        "year": "365.25 days",
        "description": "Earth is our home planet. It has liquid water on its surface and supports known life.",
        "fact": "Earth is the only planet currently known to support life."
    },
    "Mars": {
        "emoji": "🔴",
        "type": "Terrestrial planet",
        "distance": "227.9 million km",
        "day": "24.6 hours",
        "year": "687 Earth days",
        "description": "Mars is called the Red Planet because of iron-rich dust on its surface.",
        "fact": "Mars has the largest volcano known in the solar system: Olympus Mons."
    },
    "Jupiter": {
        "emoji": "🪐",
        "type": "Gas giant",
        "distance": "778.6 million km",
        "day": "9.9 hours",
        "year": "11.86 Earth years",
        "description": "Jupiter is the largest planet in the solar system.",
        "fact": "Jupiter has a giant storm called the Great Red Spot."
    },
    "Saturn": {
        "emoji": "🪐",
        "type": "Gas giant",
        "distance": "1.43 billion km",
        "day": "10.7 hours",
        "year": "29.4 Earth years",
        "description": "Saturn is famous for its beautiful ring system.",
        "fact": "Saturn is less dense than water on average."
    },
    "Uranus": {
        "emoji": "🔵",
        "type": "Ice giant",
        "distance": "2.87 billion km",
        "day": "17.2 hours",
        "year": "84 Earth years",
        "description": "Uranus is an ice giant that rotates on its side.",
        "fact": "Uranus has an extreme axial tilt."
    },
    "Neptune": {
        "emoji": "🔵",
        "type": "Ice giant",
        "distance": "4.50 billion km",
        "day": "16.1 hours",
        "year": "165 Earth years",
        "description": "Neptune is the farthest recognised planet from the Sun.",
        "fact": "Neptune has extremely fast winds."
    }
}

elements = {
    "Hydrogen": ("H", 1, "Non-metal", "Lightest chemical element."),
    "Helium": ("He", 2, "Noble gas", "Used in balloons."),
    "Lithium": ("Li", 3, "Alkali metal", "Used in rechargeable batteries."),
    "Carbon": ("C", 6, "Non-metal", "Essential to known life."),
    "Nitrogen": ("N", 7, "Non-metal", "Makes up most of Earth's atmosphere."),
    "Oxygen": ("O", 8, "Non-metal", "Important for aerobic respiration."),
    "Sodium": ("Na", 11, "Alkali metal", "Found in common table salt."),
    "Magnesium": ("Mg", 12, "Alkaline earth metal", "Important in many biological processes."),
    "Aluminium": ("Al", 13, "Metal", "Used in cans and aircraft."),
    "Silicon": ("Si", 14, "Metalloid", "Important in computer chips."),
    "Iron": ("Fe", 26, "Transition metal", "Used in steel production."),
    "Copper": ("Cu", 29, "Transition metal", "An excellent electrical conductor."),
    "Silver": ("Ag", 47, "Transition metal", "A very good electrical conductor."),
    "Gold": ("Au", 79, "Transition metal", "A precious metal."),
    "Mercury": ("Hg", 80, "Metal", "A metal that is liquid at room temperature."),
    "Uranium": ("U", 92, "Actinide", "Used as fuel in some nuclear reactors.")
}

organs = {
    "Brain": {
        "emoji": "🧠",
        "system": "Nervous system",
        "function": "Controls thinking, memory, movement and many body activities."
    },
    "Heart": {
        "emoji": "❤️",
        "system": "Circulatory system",
        "function": "Pumps blood throughout the body."
    },
    "Lungs": {
        "emoji": "🫁",
        "system": "Respiratory system",
        "function": "Exchange oxygen and carbon dioxide."
    },
    "Stomach": {
        "emoji": "🍽️",
        "system": "Digestive system",
        "function": "Mixes food with digestive juices and helps digestion."
    },
    "Kidneys": {
        "emoji": "🫘",
        "system": "Urinary system",
        "function": "Filter blood and help produce urine."
    },
    "Liver": {
        "emoji": "🧬",
        "system": "Digestive system",
        "function": "Processes nutrients, produces bile and performs many other functions."
    },
    "Small Intestine": {
        "emoji": "🔬",
        "system": "Digestive system",
        "function": "Absorbs most nutrients from digested food."
    },
    "Skin": {
        "emoji": "🧍",
        "system": "Integumentary system",
        "function": "Protects the body and helps regulate temperature."
    }
}


# ----------------------------------
# SIDEBAR NAVIGATION
# ----------------------------------

st.sidebar.markdown("# 🔬 SCIENCE")
st.sidebar.markdown("### EXPLORER")
st.sidebar.caption("Your interactive science museum")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Space Explorer",
        "Human Body",
        "Chemistry Lab",
        "Physics Lab",
        "Science Facts",
        "Science Quiz"
    ]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### 🌍 EXPLORE THE UNKNOWN")
st.sidebar.caption("Learn something new every day.")
st.sidebar.markdown("---")
st.sidebar.caption("Science Explorer © 2026")
st.sidebar.caption("Developed by Arhaan")


# ----------------------------------
# HOME PAGE
# ----------------------------------

if page == "Home":

    st.markdown("""
    <div class="hero">
        <h1>🔬 Science Explorer</h1>
        <p>Discover the wonders of science, from the smallest atoms
        to the largest galaxies.</p>
        <p><b>EXPLORE. LEARN. DISCOVER.</b></p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<p class="section-title">Welcome to the world of science</p>',
                unsafe_allow_html=True)

    st.write(
        "Science Explorer is an interactive learning platform "
        "designed to make science interesting and easy to understand."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="science-card">
            <h3>🌌 Space Explorer</h3>
            <p>Discover planets, stars and the solar system.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="science-card">
            <h3>⚗️ Chemistry Lab</h3>
            <p>Explore chemical elements and the periodic table.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="science-card">
            <h3>🧠 Science Quiz</h3>
            <p>Test your scientific knowledge with interactive quizzes.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="science-card">
            <h3>🧬 Human Body</h3>
            <p>Understand organs and different body systems.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="science-card">
            <h3>⚡ Physics Lab</h3>
            <p>Learn about force, energy, motion and electricity.</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class="science-card">
            <h3>💡 Science Facts</h3>
            <p>Discover fascinating facts about our universe.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("💡 Science Fact of the Day")

    daily_facts = [
        "Light travels at approximately 300,000 kilometres per second in a vacuum.",
        "The Sun is a star at the centre of our solar system.",
        "An adult human skeleton usually has 206 bones.",
        "Water can naturally exist as a solid, liquid and gas.",
        "Sound cannot travel through a vacuum."
    ]

    st.info(random.choice(daily_facts))

    st.markdown("---")
    st.caption("Keep questioning. Keep discovering.")


# ----------------------------------
# SPACE EXPLORER
# ----------------------------------

elif page == "Space Explorer":

    st.title("🌌 Space Explorer")
    st.write("Travel through our solar system and explore its planets.")

    st.info("Our solar system has eight recognised planets.")

    planet = st.selectbox("Select a planet", list(planets.keys()))

    data = planets[planet]

    st.markdown(f"# {data['emoji']} {planet}")

    st.markdown(f"""
    <div class="science-card">
        <h3>{planet}</h3>
        <p>{data['description']}</p>
        <p><b>Planet type:</b> {data['type']}</p>
        <p><b>Distance from Sun:</b> {data['distance']}</p>
        <p><b>Rotation period:</b> {data['day']}</p>
        <p><b>Revolution period:</b> {data['year']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("⭐ Did you know?")
    st.success(data["fact"])

    st.subheader("Solar System Order")

    st.write(
        "☀️ Sun → Mercury → Venus → Earth → Mars → "
        "Jupiter → Saturn → Uranus → Neptune"
    )

    st.caption(
        "Distances and orbital periods are approximate. "
        "The planets are not shown to scale."
    )


# ----------------------------------
# HUMAN BODY
# ----------------------------------

elif page == "Human Body":

    st.title("🧬 Human Body Explorer")

    st.write(
        "Explore the organs that help the human body function."
    )

    organ = st.selectbox("Choose an organ", list(organs.keys()))

    data = organs[organ]

    st.markdown(f"# {data['emoji']} {organ}")

    st.markdown(f"""
    <div class="science-card">
        <h3>{organ}</h3>
        <p><b>Body system:</b> {data['system']}</p>
        <p><b>Main function:</b> {data['function']}</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("Major Body Systems")

    systems = {
        "🧠 Nervous System": "Controls and coordinates body activities.",
        "❤️ Circulatory System": "Transports blood, oxygen and nutrients.",
        "🫁 Respiratory System": "Helps in breathing and gas exchange.",
        "🍎 Digestive System": "Breaks down food and absorbs nutrients.",
        "🦴 Skeletal System": "Supports the body and protects organs.",
        "💪 Muscular System": "Helps the body move."
    }

    for name, description in systems.items():
        with st.expander(name):
            st.write(description)


# ----------------------------------
# CHEMISTRY LAB
# ----------------------------------

elif page == "Chemistry Lab":

    st.title("⚗️ Chemistry Lab")

    st.write("Discover chemical elements and their properties.")

    st.info(
        "The periodic table organises elements according to "
        "their atomic numbers and properties."
    )

    element = st.selectbox(
        "Choose an element",
        list(elements.keys())
    )

    symbol, number, category, description = elements[element]

    col1, col2 = st.columns(2)

    with col1:
        st.markdown(f"""
        <div class="science-card">
            <h1 style="text-align:center;font-size:65px;color:#67d5df">
                {symbol}
            </h1>
            <h2 style="text-align:center">{element}</h2>
            <h3 style="text-align:center">Atomic Number: {number}</h3>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.metric("Atomic Number", number)
        st.metric("Element Symbol", symbol)
        st.write("**Category:**", category)
        st.write("**Description:**", description)

    st.markdown("---")
    st.subheader("🧪 Chemistry Concepts")

    concepts = {
        "Atom": "The basic unit of an element.",
        "Molecule": "Two or more atoms chemically bonded together.",
        "Element": "A pure substance consisting of one type of atom.",
        "Compound": "A substance formed when different elements chemically combine.",
        "Chemical Reaction": "A process in which substances change into new substances."
    }

    for name, definition in concepts.items():
        with st.expander(name):
            st.write(definition)


# ----------------------------------
# PHYSICS LAB
# ----------------------------------

elif page == "Physics Lab":

    st.title("⚡ Physics Lab")

    st.write("Understand how the physical world works.")

    topic = st.selectbox(
        "Choose a physics topic",
        [
            "Force",
            "Motion",
            "Energy",
            "Gravity",
            "Electricity",
            "Sound",
            "Light",
            "Pressure"
        ]
    )

    physics = {
        "Force": "A force is a push or pull that can change an object's motion or shape.",
        "Motion": "Motion is the change in position of an object with time.",
        "Energy": "Energy is the ability to do work.",
        "Gravity": "Gravity is the attractive interaction between objects with mass.",
        "Electricity": "Electricity involves electric charges and their effects.",
        "Sound": "Sound is a mechanical wave that travels through a medium.",
        "Light": "Light is electromagnetic radiation visible to the human eye.",
        "Pressure": "Pressure is force acting per unit area."
    }

    st.markdown(f"""
    <div class="science-card">
        <h2>⚡ {topic}</h2>
        <p>{physics[topic]}</p>
    </div>
    """, unsafe_allow_html=True)

    st.subheader("🔢 Physics Calculator")

    st.write("Calculate speed using distance and time.")

    distance = st.number_input(
        "Distance (metres)",
        min_value=0.0,
        value=100.0
    )

    time = st.number_input(
        "Time (seconds)",
        min_value=0.0,
        value=10.0
    )

    if st.button("Calculate Speed"):
        if time > 0:
            speed = distance / time
            st.success(f"Speed = {speed:.2f} m/s")
        else:
            st.error("Time must be greater than zero.")

    st.latex(r"Speed = \frac{Distance}{Time}")


# ----------------------------------
# SCIENCE FACTS
# ----------------------------------

elif page == "Science Facts":

    st.title("💡 Amazing Science Facts")

    facts = [
        "The Sun contains more than 99% of the total mass of the solar system.",
        "Octopuses have three hearts.",
        "The human brain contains billions of neurons.",
        "Lightning is hotter than the surface of the Sun.",
        "A day on Venus is longer than its year.",
        "The Moon is slowly moving away from Earth.",
        "Plants use photosynthesis to convert light energy into chemical energy.",
        "Neutron stars are incredibly dense astronomical objects.",
        "Water expands when it freezes under ordinary atmospheric pressure.",
        "Sound travels faster in water than in air."
    ]

    for i, fact in enumerate(facts, start=1):
        st.markdown(
            f'<div class="fact"><b>FACT {i}</b><br>{fact}</div>',
            unsafe_allow_html=True
        )


# ----------------------------------
# SCIENCE QUIZ
# ----------------------------------

elif page == "Science Quiz":

    st.title("🧠 Science Knowledge Quiz")

    st.write("Challenge yourself with science questions!")

    questions = [
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["Earth", "Mars", "Venus", "Jupiter"],
            "answer": "Mars"
        },
        {
            "question": "Which gas do plants absorb during photosynthesis?",
            "options": ["Oxygen", "Nitrogen", "Carbon dioxide", "Hydrogen"],
            "answer": "Carbon dioxide"
        },
        {
            "question": "What is the chemical symbol of Gold?",
            "options": ["Ag", "Au", "Fe", "Cu"],
            "answer": "Au"
        },
        {
            "question": "Which organ pumps blood?",
            "options": ["Brain", "Lungs", "Heart", "Kidneys"],
            "answer": "Heart"
        },
        {
            "question": "What is the SI unit of force?",
            "options": ["Joule", "Watt", "Newton", "Pascal"],
            "answer": "Newton"
        },
        {
            "question": "Which is the largest planet?",
            "options": ["Saturn", "Earth", "Jupiter", "Neptune"],
            "answer": "Jupiter"
        },
        {
            "question": "What is the centre of an atom called?",
            "options": ["Electron", "Nucleus", "Shell", "Molecule"],
            "answer": "Nucleus"
        },
        {
            "question": "Which vitamin can the body produce with help from sunlight?",
            "options": ["Vitamin A", "Vitamin B12", "Vitamin C", "Vitamin D"],
            "answer": "Vitamin D"
        },
        {
            "question": "What is the boiling point of water at standard atmospheric pressure?",
            "options": ["50°C", "75°C", "100°C", "150°C"],
            "answer": "100°C"
        },
        {
            "question": "Which force attracts objects towards Earth?",
            "options": ["Friction", "Magnetism", "Gravity", "Tension"],
            "answer": "Gravity"
        }
    ]

    if "quiz_submitted" not in st.session_state:
        st.session_state.quiz_submitted = False

    if "quiz_answers" not in st.session_state:
        st.session_state.quiz_answers = {}

    if st.button("🔄 Start / Reset Quiz"):
        st.session_state.quiz_submitted = False
        st.session_state.quiz_answers = {}
        st.rerun()

    for i, q in enumerate(questions):

        st.markdown(f"### Question {i+1}")
        st.write(q["question"])

        previous = st.session_state.quiz_answers.get(
            str(i), None
        )

        answer = st.radio(
            "Choose your answer:",
            q["options"],
            key=f"question_{i}",
            index=q["options"].index(previous)
            if previous in q["options"] else None,
            disabled=st.session_state.quiz_submitted
        )

        if answer is not None:
            st.session_state.quiz_answers[str(i)] = answer

        st.markdown("---")

    if not st.session_state.quiz_submitted:

        if st.button("Submit My Answers", type="primary"):

            if len(st.session_state.quiz_answers) != len(questions):
                st.warning("Please answer all questions first.")
            else:
                st.session_state.quiz_submitted = True
                st.rerun()

    else:

        score = sum(
            st.session_state.quiz_answers[str(i)] == q["answer"]
            for i, q in enumerate(questions)
        )

        st.markdown("## 🏆 Your Results")

        st.metric("Your Score", f"{score} / {len(questions)}")

        st.progress(score / len(questions))

        if score == 10:
            st.success("Excellent! You are a Science Champion!")
        elif score >= 7:
            st.success("Great work! You know your science.")
        elif score >= 4:
            st.info("Good effort! Keep learning.")
        else:
            st.warning("Keep practising. You can improve!")

        st.subheader("Answer Review")

        for i, q in enumerate(questions):

            selected = st.session_state.quiz_answers[str(i)]

            if selected == q["answer"]:
                st.success(f"{i+1}. Correct: {q['answer']}")
            else:
                st.error(
                    f"{i+1}. Your answer: {selected} | "
                    f"Correct answer: {q['answer']}"
                )


# ----------------------------------
# FOOTER
# ----------------------------------

st.markdown("---")

st.markdown("""
<div style="text-align:center;padding:20px;color:#94a3b8;">
    <h3 style="color:#67d5df;">🔬 SCIENCE EXPLORER</h3>
    <p>Explore the universe. Understand the science.</p>
    <p>Developed by Arhaan</p>
    <p>© 2026 Science Explorer. All rights reserved.</p>
</div>
""", unsafe_allow_html=True)
