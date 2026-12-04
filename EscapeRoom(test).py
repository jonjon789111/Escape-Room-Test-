import streamlit as st
import time
import base64
import random
import streamlit.components.v1 as components

SECRET_FILE_DATA = {

    "file_001": {
        "number": "FILE 001",
        "title": "The Incident Report",
        "date": "October 14, 1998",
        "location": "The Blackboard",
        "content": """
SUBJECT: Disappearance of Student Elias Navarro

An incident occurred inside Classroom 204 on the evening
of October 14, 1998.

Elias Navarro, a student enrolled at the school, was
reported missing after an unauthorized after-class activity.

According to the initial report, Elias was last seen
entering Classroom 204 with his assigned teacher.

However, when school personnel arrived, the classroom
was empty.

No signs of forced entry or departure were found.

In the following days, several students and employees
reported hearing footsteps, knocking, and a voice coming
from the locked classroom.

Some claimed to have seen a student standing near the
blackboard, despite the room being unoccupied.

Due to repeated reports and concerns regarding student
safety, Classroom 204 was permanently closed.

All records concerning the incident were classified.

HANDWRITTEN NOTE:

"We were told to forget what happened.
But someone is still in that room."
"""
    },

    "file_002": {
        "number": "FILE 002",
        "title": "The Teacher's Personal Record",
        "date": "October 18, 1998",
        "location": "The Teacher's Desk",
        "content": """
AUTHOR: Ms. Amelia Reyes

I can no longer pretend that nothing happened.

Elias was not supposed to participate in the activity
that evening. I was instructed to supervise an experiment
involving an unusual device installed inside Classroom 204.

The administration claimed it was part of a private
academic study.

During the experiment, the lights went out. The device
stopped functioning, and Elias disappeared before I
could reach him.

I reported everything, but my statement was never
included in the official investigation.

Since then, I have repeatedly seen Elias inside
the classroom.

He appears near the blackboard, beside the teacher's
desk, and sometimes directly in front of me.

He does not speak.

He simply stares.

I believe he is trying to show me something.

HANDWRITTEN NOTE:

"If anyone finds this record, please don't assume
he's trying to hurt you. He wants someone to know
what happened."
"""
    },

    "file_003": {
        "number": "FILE 003",
        "title": "The Investigation Notes",
        "date": "October 22, 1998",
        "location": "The Library",
        "content": """
INVESTIGATION STATUS: TERMINATED

Further examination of Classroom 204 revealed that
the experiment was not part of any officially approved
school program.

The device installed inside the classroom was designed
to investigate unusual electromagnetic activity.

According to recovered documents, the experiment was
intended to produce and observe a temporary energy field.

However, the equipment malfunctioned during the evening
of October 14.

Witness statements indicate that the classroom
experienced a sudden power failure immediately before
Elias disappeared.

The investigation also uncovered evidence that the
administration had ordered the removal of several
documents concerning the experiment.

Ms. Amelia Reyes was instructed not to discuss the
incident with students, parents, or external investigators.

No explanation was provided regarding Elias's whereabouts.

The investigation was terminated under administrative
orders.

HANDWRITTEN NOTE:

"The equipment was shut down.
So why does the classroom still show signs of activity?"
"""
    },

    "file_004": {
        "number": "FILE 004",
        "title": "The Final Report",
        "date": "October 30, 1998",
        "location": "The Exit Door",
        "content": """
FINAL FINDINGS — CLASSROOM 204

The recovered technical records indicate that the
experiment created an unstable energy field inside
the classroom.

During the malfunction, Elias was caught within the field.

The device was immediately shut down, but Elias was
never recovered.

The remaining records suggest that the experiment
caused an unexplained phenomenon: a residual presence
associated with Elias remained inside Classroom 204.

This explains the repeated sightings reported by
school personnel following the incident.

The figure appearing inside the classroom is believed
to be Elias himself.

His appearances are frequently associated with the
locations of the missing experiment records.

The administration subsequently ordered the destruction
of all remaining equipment and documents.

Classroom 204 was sealed permanently.

Ms. Amelia Reyes was transferred to another institution
and instructed never to discuss the incident again.

FINAL HANDWRITTEN STATEMENT — MS. AMELIA REYES

"I watched him disappear, and I did nothing."

"I thought closing the classroom would end everything."

"But he never left."

"He's still waiting for someone to find out
what we did to him."
"""
    }

}

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="The Locked Classroom",
    page_icon="🔒",
    layout="wide"
)

defaults = {
    "page": "home",
    "lives": 3,
    "hints": 2,
    "show_jumpscare": False,
    "music_enabled": True,
    "jumpscare_video": "jumpscare.mp3",
    "time_limit": 1200,
    "start_time": None,
    "question_number": 0,
    "current_object": None,
    
    # ROOM PROGRESS
    "room1_cleared": False,
    "room2_cleared": False,
    "room3_cleared": False,
    "room4_cleared": False,

    # KEY COLLECTION
    "keys_collected": [],

    # SECRET FILES
    "secret_files": [],
    "current_secret_file": None,

    # GAME STATUS
    "game_over": False,
    "feedback": "",
    "hint_message": "",
    "hint_used_this_question": False,
    "answer_history": [],
    "wrong_answers": 0,
    "hints_used": 0,
    "end_time": None,
    
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ==========================================
# BACKGROUND MUSIC
# ==========================================



def background_music():

    with open("background.mp3", "rb") as audio_file:
        audio_data = base64.b64encode(
            audio_file.read()
        ).decode("utf-8")

    audio_html = """
    <script>

        const parentDoc = window.parent.document;

        let bgMusic = parentDoc.getElementById("background-music");

        if (!bgMusic) {

            bgMusic = parentDoc.createElement("audio");

            bgMusic.id = "background-music";
            bgMusic.src = "data:audio/mpeg;base64,AUDIO_DATA";
            bgMusic.loop = true;
            bgMusic.volume = 0.25;

            parentDoc.body.appendChild(bgMusic);
        }

        bgMusic.muted = MUSIC_MUTED;

        if (!bgMusic.muted && bgMusic.paused) {
            bgMusic.play().catch(error => {
                console.log("Background music error:", error);
            });
        }

    </script>
    """

    audio_html = audio_html.replace(
        "AUDIO_DATA",
        audio_data
    )

    audio_html = audio_html.replace(
    "MUSIC_MUTED",
    str(not st.session_state.music_enabled).lower()
)

    components.html(audio_html, height=0)

def music_control():

    if st.session_state.music_enabled:
        label = "🔊 SOUND ON"
    else:
        label = "🔇 SOUND OFF"

    if st.button(label, key="music_toggle"):
        st.session_state.music_enabled = not st.session_state.music_enabled
        st.rerun()
        
# ==========================================
# SHARED DESIGN
# ==========================================

def design():

    backgrounds = {
        "home": "klasrum.jpg",
        "story": "klasrum.jpg",
        "room1": "room1_bg.jpg",
        "room2": "room2_bg.webp",
        "room3": "room3_bg.jpg",
        "room4": "room4_bg.avif"
    }

    current_page = st.session_state.get("page", "home")
    background_file = backgrounds.get(current_page, "klasrum.jpg")

    blur = "blur(6px)" if current_page != "home" else "none"

    try:
        with open(background_file, "rb") as image:
            encoded_image = base64.b64encode(image.read()).decode()

    except FileNotFoundError:
        st.error(f"Background image not found: {background_file}")
        return

    st.markdown(f"""
    <style>

    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;500;600;700;800;900&family=Cormorant+Garamond:wght@400;500;600;700&display=swap');

    /* GLOBAL APP */

    .stApp {{
        background: transparent;
        color: #F4F1EA;
        font-family: 'Cormorant Garamond', serif;
    }}

    /* CINEMATIC BACKGROUND */

    .stApp::before {{
        content: "";
        position: fixed;
        inset: -15px;
        z-index: -3;

        background-image:
            linear-gradient(
                90deg,
                rgba(9, 13, 21, 0.72),
                rgba(16, 24, 39, 0.45),
                rgba(9, 13, 21, 0.72)
            ),
            linear-gradient(
                rgba(16, 24, 39, 0.35),
                rgba(16, 24, 39, 0.72)
            ),
            url("data:image/jpeg;base64,{encoded_image}");

        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;

        filter: {blur};

        animation: backgroundReveal 1.2s ease-out;
    }}

    .stApp::after {{
        content: "";
        position: fixed;
        inset: 0;
        z-index: -2;
        pointer-events: none;

        background:
            radial-gradient(
                ellipse at center,
                transparent 25%,
                rgba(0, 0, 0, 0.25) 65%,
                rgba(0, 0, 0, 0.72) 120%
            );
    }}

    @keyframes backgroundReveal {{
        from {{
            opacity: 0.5;
            transform: scale(1.035);
        }}
        to {{
            opacity: 1;
            transform: scale(1);
        }}
    }}

    .stApp .block-container {{
        position: relative;
        z-index: 1;
    }}

    .stApp [data-testid="stHeader"] {{
        background: transparent;
    }}

    /* PAGE SPACING */

    .block-container {{
        max-width: 1150px;
        padding-top: 3.5rem !important;
        padding-bottom: 3rem !important;
    }}

    /* MAIN TITLE */

    .main-title {{
        font-family: Cinzel, serif;
        font-size: clamp(40px, 5vw, 68px);
        font-weight: 900;
        letter-spacing: 5px;
        line-height: 1.2;
        color: #F4E5BF;
        text-align: center;

        text-shadow:
            0 3px 5px rgba(0, 0, 0, 0.8),
            0 0 20px rgba(181, 154, 96, 0.25),
            0 0 45px rgba(181, 154, 96, 0.12);

        animation: titleReveal 1s ease-out;
    }}

    @keyframes titleReveal {{
        from {{
            opacity: 0;
            transform: translateY(12px);
            letter-spacing: 10px;
        }}
        to {{
            opacity: 1;
            transform: translateY(0);
            letter-spacing: 5px;
        }}
    }}

    /* SUBTITLE */

    .subtitle {{
        font-family: 'Cormorant Garamond', serif;
        font-size: 25px;
        font-weight: 600;
        letter-spacing: 2px;
        color: #D4C39C;
        text-align: center;
        text-shadow: 0 2px 5px rgba(0,0,0,0.7);
    }}

    /* GOLD DIVIDER */

    .gold-line {{
        width: 75%;
        height: 2px;
        margin: 28px auto;

        background: linear-gradient(
            to right,
            transparent,
            #806333,
            #E2C47D,
            #FFF0C9,
            #E2C47D,
            #806333,
            transparent
        );

        box-shadow:
            0 0 8px rgba(181, 154, 96, 0.35),
            0 0 18px rgba(181, 154, 96, 0.12);
    }}

    /* SECTION TITLES */

    .section-title {{
        font-family: Cinzel, serif;
        color: #E2C47D;
        font-size: 17px;
        font-weight: 800;
        letter-spacing: 2.5px;
        line-height: 1.5;

        text-shadow:
            0 2px 5px rgba(0,0,0,0.6),
            0 0 12px rgba(226, 196, 125, 0.15);
    }}

    /* STORY TEXT */

    .story-text {{
        font-family: 'Cormorant Garamond', serif;
        color: #E0E3E8;
        font-size: 22px;
        font-weight: 500;
        line-height: 1.8;
        letter-spacing: 0.3px;
        text-shadow: 0 2px 4px rgba(0,0,0,0.65);
    }}

    /* GENERAL TEXT */

    .stMarkdown p,
    .stMarkdown li {{
        font-family: 'Cormorant Garamond', serif;
        color: #E8E0D1;
        font-size: 19px;
        line-height: 1.6;
    }}

    /* CHALLENGE CONTAINERS */

    div[data-testid="stVerticalBlockBorderWrapper"] {{
        position: relative;
        overflow: hidden;

        background:
            linear-gradient(
                145deg,
                rgba(48, 39, 29, 0.97),
                rgba(25, 29, 38, 0.98) 55%,
                rgba(15, 21, 31, 0.98)
            );

        border: 1px solid rgba(181, 154, 96, 0.85) !important;
        border-radius: 15px !important;

        box-shadow:
            0 12px 32px rgba(0, 0, 0, 0.48),
            inset 0 0 25px rgba(181, 154, 96, 0.06),
            0 0 18px rgba(181, 154, 96, 0.06);

        padding: 10px;

        transition:
            border-color 0.3s ease,
            box-shadow 0.3s ease;
    }}

    div[data-testid="stVerticalBlockBorderWrapper"]:hover {{
        border-color: #D8B96F !important;

        box-shadow:
            0 14px 35px rgba(0, 0, 0, 0.55),
            inset 0 0 28px rgba(181, 154, 96, 0.09),
            0 0 20px rgba(181, 154, 96, 0.12);
    }}

    /* QUESTION TEXT */

    div[data-testid="stVerticalBlockBorderWrapper"] .stMarkdown p {{
        color: #E8DFCE;
        font-family: 'Cormorant Garamond', serif;
        font-size: 21px;
        line-height: 1.7;
    }}

    /* EQUATION PRESENTATION */

    div[data-testid="stVerticalBlockBorderWrapper"] .stLatex {{
        background:
            linear-gradient(
                135deg,
                rgba(9, 15, 24, 0.92),
                rgba(28, 30, 35, 0.96)
            );

        border: 1px solid rgba(181, 154, 96, 0.55);
        border-radius: 12px;
        padding: 22px 12px;
        margin: 15px 0 22px 0;

        box-shadow:
            inset 0 0 20px rgba(0, 0, 0, 0.45),
            0 0 15px rgba(181, 154, 96, 0.08);
    }}

    /* ANSWER INPUT */

    div[data-testid="stTextInput"] label {{
        color: #D8B96F !important;
        font-family: Cinzel, serif;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1.5px;
    }}

    div[data-testid="stTextInput"] input {{
        background: rgba(13, 19, 29, 0.96);
        color: #F4E5BF;
        border: 1px solid #8C774D;
        border-radius: 8px;
        min-height: 48px;
        font-family: 'Cormorant Garamond', serif;
        font-size: 19px;

        box-shadow:
            inset 0 2px 8px rgba(0,0,0,0.35);
    }}

    div[data-testid="stTextInput"] input:focus {{
        border-color: #E2C47D;

        box-shadow:
            0 0 0 1px rgba(226, 196, 125, 0.3),
            0 0 14px rgba(216, 185, 111, 0.18);
    }}

    /* BUTTON BASE STYLE */

    div[data-testid="stButton"] button {{
        min-height: 52px;
        border-radius: 9px;
        font-family: Cinzel, serif;
        font-size: 13px;
        font-weight: 800;
        letter-spacing: 1.5px;
        transition: all 0.22s ease;

        box-shadow:
            0 4px 10px rgba(0, 0, 0, 0.3);
    }}

    /* PRIMARY BUTTONS */

    div[data-testid="stButton"] button[kind="primary"] {{
        background: linear-gradient(
            145deg,
            #806B43,
            #A98B52,
            #715B36
        ) !important;

        color: #FFF5DC !important;
        border: 1px solid #D8B96F !important;
    }}

    div[data-testid="stButton"] button[kind="primary"]:hover {{
        background: linear-gradient(
            145deg,
            #A78B53,
            #D0B36F,
            #987A43
        ) !important;

        border-color: #F5DFA6 !important;
        transform: translateY(-2px);

        box-shadow:
            0 6px 16px rgba(181, 154, 96, 0.3);
    }}

    /* SECONDARY BUTTONS */

    div[data-testid="stButton"] button[kind="secondary"] {{
        background: linear-gradient(
            145deg,
            #293342,
            #1B2532
        ) !important;

        color: #E5D4AA !important;
        border: 1px solid #8C774D !important;
    }}

    div[data-testid="stButton"] button[kind="secondary"]:hover {{
        background: linear-gradient(
            145deg,
            #3B4858,
            #293342
        ) !important;

        border-color: #D8B96F !important;
        color: #FFF0C9 !important;
        transform: translateY(-2px);
    }}

    /* BUTTON FOCUS */

    div[data-testid="stButton"] button:focus:not(:active) {{
        border-color: #E2C47D !important;
        box-shadow: 0 0 0 2px rgba(216, 185, 111, 0.25);
    }}

    /* GAME HUD */

    .hud-container {{
        display: flex;
        justify-content: center;
        gap: 16px;
        margin: 24px auto;
        max-width: 800px;
    }}

    .hud-item {{
        flex: 1;

        background: linear-gradient(
            145deg,
            rgba(48, 42, 32, 0.97),
            rgba(20, 27, 38, 0.98)
        );

        border: 1px solid #A88A51;
        border-radius: 12px;
        padding: 17px 12px;
        text-align: center;

        box-shadow:
            0 7px 20px rgba(0, 0, 0, 0.42),
            inset 0 0 18px rgba(181, 154, 96, 0.07);
    }}

    .hud-icon {{
        font-size: 26px;
        color: #E2C47D;
        margin-bottom: 5px;

        text-shadow:
            0 0 12px rgba(226, 196, 125, 0.35);
    }}

    .hud-label {{
        font-family: Cinzel, serif;
        font-size: 11px;
        font-weight: 700;
        color: #C6B78E;
        letter-spacing: 2px;
    }}

    .hud-value {{
        font-family: Cinzel, serif;
        font-size: 27px;
        font-weight: 800;
        color: #F4E5BF;

        text-shadow:
            0 0 8px rgba(226, 196, 125, 0.2);
    }}

    /* STREAMLIT ALERTS */

    div[data-testid="stAlert"] {{
        background: rgba(23, 29, 39, 0.96);
        border: 1px solid rgba(181, 154, 96, 0.65);
        border-radius: 10px;

        box-shadow:
            0 6px 18px rgba(0, 0, 0, 0.3);
    }}

    /* RESPONSIVE DESIGN */

    @media (max-width: 600px) {{

        .block-container {{
            padding-left: 1rem !important;
            padding-right: 1rem !important;
        }}

        .hud-container {{
            gap: 8px;
        }}

        .hud-item {{
            padding: 12px 5px;
        }}

        .hud-label {{
            font-size: 9px;
            letter-spacing: 1px;
        }}

        .hud-value {{
            font-size: 21px;
        }}

        .section-title {{
            font-size: 14px;
        }}

        div[data-testid="stVerticalBlockBorderWrapper"] {{
            padding: 8px;
        }}
    }}

    /* REDUCED MOTION ACCESSIBILITY */

    @media (prefers-reduced-motion: reduce) {{
        *,
        *::before,
        *::after {{
            animation-duration: 0.01ms !important;
            transition-duration: 0.01ms !important;
        }}
    }}

    </style>
    """, unsafe_allow_html=True)

    music_control()
    background_music()

def floating_notification():

    notification = st.session_state.get("notification", "")

    if not notification:
        return

    notification_type = st.session_state.get(
        "notification_type", "success"
    )

    colors = {
        "success": "#3cb878",
        "error": "#d9534f",
        "warning": "#d9a441",
        "info": "#4b91c9"
    }

    color = colors.get(notification_type, "#d9a441")

    # UNIQUE ID FOR EVERY RENDER
    unique_id = time.time_ns()

    st.markdown(f"""
        <style>

        .floating-notification-{unique_id} {{
            position: fixed;
            top: 25px;
            right: 25px;
            z-index: 999999;
            background: rgba(20, 20, 20, 0.96);
            border-left: 5px solid {color};
            color: white;
            padding: 16px 25px;
            border-radius: 8px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.5);
            font-size: 16px;

            animation:
                notifSlide{unique_id} 0.5s ease,
                notifFade{unique_id} 0.5s ease 2.5s forwards;

            pointer-events: none;
        }}

        @keyframes notifSlide{unique_id} {{
            from {{
                opacity: 0;
                transform: translateX(100px);
            }}
            to {{
                opacity: 1;
                transform: translateX(0);
            }}
        }}

        @keyframes notifFade{unique_id} {{
            to {{
                opacity: 0;
            }}
        }}

        </style>

        <div class="floating-notification-{unique_id}">
            {notification}
        </div>
    """, unsafe_allow_html=True)



def header(label, title, subtitle):

    st.markdown(f"""
        <div class="section-title room-label" style="text-align:center">
            {label}
        </div>

        <div class="main-title room-title">
            {title}
        </div>

        <div class="subtitle room-subtitle">
            {subtitle}
        </div>

        <div class="gold-line room-divider"></div>

        <style>
            @keyframes labelReveal {{
                from {{
                    opacity: 0;
                    letter-spacing: 12px;
                    transform: translateY(-10px);
                }}
                to {{
                    opacity: 1;
                    letter-spacing: inherit;
                    transform: translateY(0);
                }}
            }}

            @keyframes titleReveal {{
                from {{
                    opacity: 0;
                    transform: translateY(25px);
                    filter: blur(6px);
                }}
                to {{
                    opacity: 1;
                    transform: translateY(0);
                    filter: blur(0);
                }}
            }}

            @keyframes subtitleReveal {{
                from {{
                    opacity: 0;
                    transform: translateY(12px);
                }}
                to {{
                    opacity: 1;
                    transform: translateY(0);
                }}
            }}

            @keyframes dividerReveal {{
                from {{
                    opacity: 0;
                    transform: scaleX(0);
                }}
                to {{
                    opacity: 1;
                    transform: scaleX(1);
                }}
            }}

            .room-label {{
                animation: labelReveal 0.8s ease-out both;
            }}

            .room-title {{
                animation: titleReveal 1s ease-out 0.15s both;
            }}

            .room-subtitle {{
                animation: subtitleReveal 0.8s ease-out 0.45s both;
            }}

            .room-divider {{
                transform-origin: center;
                animation: dividerReveal 0.9s ease-out 0.7s both;
            }}

            @media (prefers-reduced-motion: reduce) {{
                .room-label,
                .room-title,
                .room-subtitle,
                .room-divider {{
                    animation: none !important;
                }}
            }}
        </style>
    """, unsafe_allow_html=True)
    
def presenter_mode():

    if "presenter_unlocked" not in st.session_state:
        st.session_state.presenter_unlocked = False

    with st.sidebar:

        # PRESENTER MODE DESIGN
        st.markdown("""
            <div style="
                background: linear-gradient(135deg, #172554, #1e40af);
                padding: 14px;
                border-radius: 12px;
                margin-bottom: 15px;
                border: 1px solid #3b82f6;
            ">
                <div style="font-size: 20px; font-weight: bold; color: white;">
                    🎮 Presenter Mode
                </div>
                <div style="font-size: 11px; color: #bfdbfe;">
                    THE LOCKED CLASSROOM
                </div>
            </div>
        """, unsafe_allow_html=True)

        if not st.session_state.presenter_unlocked:

            st.caption("🔐 PRESENTER ACCESS")

            password = st.text_input(
                "Enter password",
                type="password",
                key="presenter_password"
            )

            if st.button(
                "Unlock Presenter Mode",
                use_container_width=True
            ):
                if password == st.secrets["PRESENTER_PASSWORD"]:
                    st.session_state.presenter_unlocked = True
                    st.rerun()
                else:
                    st.error("Incorrect password.")

        else:

            st.success("Presenter Mode Active")

            st.markdown("##### 🏫 ROOM NAVIGATION")

            pages = {
                "01 | Blackboard": "room1",
                "02 | Teacher's Desk": "room2",
                "03 | Library": "room3",
                "04 | Exit Door": "room4"
            }

            for name, page in pages.items():

                if st.button(name, use_container_width=True):

                    start_presenter_room(page)

            st.markdown("##### 📂 OTHER PAGES")

            other_pages = {
                "🏠 Home Page": "home",
                "📖 Story": "story",
                "🏆 Achievements": "achievements",
                "📋 Answer History": "review"
            }

            for name, page in other_pages.items():

                if st.button(name, use_container_width=True):

                    st.session_state.page = page
                    st.rerun()

            st.divider()

            if st.button(
                "🔒 Exit Presenter Mode",
                use_container_width=True,
                type="secondary"
            ):
                reset_game()
            
                st.session_state.presenter_unlocked = False
                st.session_state.page = "home"
            
                st.rerun()
                            
# ==========================================
# GAME FUNCTIONS
# ==========================================

def reset_game():

    # GENERAL GAME RESET
    st.session_state.lives = 3
    st.session_state.hints = 2
    st.session_state.time_limit = 1200
    st.session_state.start_time = None
    st.session_state.question_number = 0
    st.session_state.current_object = None

    # ROOM-SPECIFIC STATES
    st.session_state.room2_object = None

    st.session_state.room3_object = None
    st.session_state.room3_completed = []

    st.session_state.room4_object = None
    st.session_state.room4_completed = []
    st.session_state.room4_notice = ""

    # ROOM PROGRESS
    st.session_state.room1_cleared = False
    st.session_state.room2_cleared = False
    st.session_state.room3_cleared = False
    st.session_state.room4_cleared = False

    # KEY COLLECTION
    st.session_state.keys_collected = []

    # SECRET FILES
    st.session_state.secret_files = []
    st.session_state.current_secret_file = None

    # GAME STATUS
    st.session_state.game_over = False
    st.session_state.feedback = ""
    st.session_state.hint_message = ""
    st.session_state.hint_used_this_question = False
    st.session_state.answer_history = []
    st.session_state.wrong_answers = 0
    st.session_state.hints_used = 0
    st.session_state.end_time = None
    st.session_state.show_jumpscare = False

    # NOTIFICATIONS
    st.session_state.notification = ""
    st.session_state.notification_type = ""

    # RESET ANSWER INPUTS
    answer_keys = [
        "answer1", "answer2", "answer3",
        "r2_answer1", "r2_answer2", "r2_answer3",
        "r3_answer1", "r3_answer2", "r3_answer3",
        "r4_answer1", "r4_answer2", "r4_answer3"
    ]

    for key in answer_keys:
        st.session_state.pop(key, None)


# ==========================================
# JUMPSCARE SYSTEM
# ==========================================

def trigger_jumpscare(answer_correct):

    if answer_correct:
        chance = 0.15
    else:
        chance = 1.0

    st.session_state.show_jumpscare = (
        random.random() < chance
    )


def display_jumpscare():

    if st.session_state.show_jumpscare:

        # LOAD IMAGE
        with open("jumpscare.jpg", "rb") as image_file:
            image_data = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        # LOAD SOUND
        with open("jumpscare.mp3", "rb") as audio_file:
            audio_data = base64.b64encode(
                audio_file.read()
            ).decode("utf-8")

        unique_id = str(time.time_ns())

        html_code = """
        <script>

            const parentDoc = window.parent.document;

            // PAUSE BACKGROUND MUSIC
            const backgroundMusic =
                parentDoc.getElementById("background-music");

            if (backgroundMusic) {
                backgroundMusic.pause();
            }

            // PRELOAD JUMPSCARE SOUND
            const audio = new Audio("AUDIO_DATA");

            audio.preload = "auto";
            audio.volume = 1;

            // PRELOAD IMAGE
            const img = new Image();

            img.src = "IMAGE_DATA";

            img.onload = function() {

                // CREATE OVERLAY AFTER IMAGE LOADS
                const overlay = parentDoc.createElement("div");

                overlay.id = "jumpscare-TOKEN";

                overlay.style.position = "fixed";
                overlay.style.inset = "0";
                overlay.style.width = "100vw";
                overlay.style.height = "100vh";
                overlay.style.zIndex = "999999999";
                overlay.style.background = "black";

                img.style.width = "100%";
                img.style.height = "100%";
                img.style.objectFit = "cover";

                overlay.appendChild(img);
                parentDoc.body.appendChild(overlay);

                // PLAY SOUND
                audio.play().catch(error => {
                    console.log("Jumpscare audio error:", error);
                });

                // END AFTER 4 SECONDS
                setTimeout(() => {

                    overlay.remove();

                    audio.pause();
                    audio.currentTime = 0;

                    // RESTORE BACKGROUND MUSIC
                    if (backgroundMusic &&
                        MUSIC_ENABLED) {

                        backgroundMusic.play().catch(error => {
                            console.log("Background music error:", error);
                        });

                    }

                }, 4000);

            };

            img.onerror = function() {
                console.log("Jumpscare image failed to load.");
            };

        </script>
        """

        html_code = html_code.replace("TOKEN", unique_id)

        html_code = html_code.replace(
            "IMAGE_DATA",
            "data:image/jpeg;base64," + image_data
        )

        html_code = html_code.replace(
            "AUDIO_DATA",
            "data:audio/mpeg;base64," + audio_data
        )

        html_code = html_code.replace(
            "MUSIC_ENABLED",
            str(st.session_state.music_enabled).lower()
        )

        components.html(html_code, height=0)

        st.session_state.show_jumpscare = False


def start_presenter_room(room):

    reset_game()

    st.session_state.page = room

    # Start the timer immediately
    st.session_state.start_time = time.time()

    st.rerun()
    
def start_game():

    reset_game()
    st.session_state.start_time = time.time()
    st.session_state.page = "room1"
    
def wrong_answer():

    st.session_state.lives -= 1
    st.session_state.wrong_answers += 1

    if "start_time" in st.session_state:
        st.session_state.start_time -= 5

    if st.session_state.lives <= 0:
        st.session_state.game_over = True

def save_attempt(room, challenge, question, answer, correct_answer, is_correct):

    attempt = {
        "room": room,
        "challenge": challenge,
        "question": question,
        "your_answer": answer,
        "correct_answer": correct_answer,
        "is_correct": is_correct
    }

    st.session_state.answer_history.append(attempt)
        
def use_hint(message):

    if st.session_state.hint_used_this_question:
        st.warning("You already used a hint for this question.")

    elif st.session_state.hints > 0:
        st.session_state.hints -= 1
        st.session_state.hint_used_this_question = True
        st.session_state.hint_message = message
        st.session_state.hints_used += 1

    else:
        st.warning("No hints remaining.")


@st.fragment(run_every="1s")
def game_status():

    if st.session_state.start_time is None:
        remaining = st.session_state.time_limit
    else:
        elapsed = time.time() - st.session_state.start_time
        remaining = max(0, int(st.session_state.time_limit - elapsed))

    minutes, seconds = divmod(remaining, 60)

    st.markdown("---")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            label="♥ LIVES",
            value=st.session_state.lives
        )

    with col2:
        st.metric(
            label="✦ HINTS",
            value=st.session_state.hints
        )

    with col3:
        st.metric(
            label="◷ TIME LEFT",
            value=f"{minutes:02d}:{seconds:02d}"
        )

    st.markdown("---")

    if remaining <= 0:
        st.session_state.game_over = True
        st.rerun()

def key_inventory():

    keys = {
        "Bronze Key": "Room 1",
        "Silver Key": "Room 2",
        "Gold Key": "Room 3",
        "Crystal Key": "Room 4"
    }

    collected = len(st.session_state.keys_collected)

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <style>
        html, body {{
            margin: 0;
            padding: 0;
            background: transparent;
            font-family: Arial, sans-serif;
        }}

        .key-inventory {{
            background: rgba(12, 18, 30, 0.94);
            border: 1px solid rgba(255, 255, 255, 0.22);
            border-radius: 16px;
            padding: 22px;
            color: white;
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.65);
            backdrop-filter: blur(10px);
        }}

        .key-title {{
            font-size: 22px;
            font-weight: bold;
            color: #f5d58a;
            margin-bottom: 8px;
        }}

        .key-count {{
            color: #cccccc;
            font-size: 13px;
            margin-bottom: 18px;
        }}

        .key-item {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 13px;
            margin-top: 9px;
            border-radius: 9px;
            background: rgba(255, 255, 255, 0.08);
            border: 1px solid rgba(255, 255, 255, 0.08);
            font-size: 14px;
        }}

        .key-collected {{
            color: #8ee6a1;
            font-weight: bold;
        }}

        .key-locked {{
            color: #bbbbbb;
        }}
    </style>
    </head>

    <body>
        <div class="key-inventory">
            <div class="key-title">🔑 KEY INVENTORY</div>

            <div class="key-count">
                {collected}/4 KEYS COLLECTED
            </div>
    """

    for key in keys:
        if key in st.session_state.keys_collected:
            status = "🔓 COLLECTED"
            css_class = "key-collected"
        else:
            status = "🔒 LOCKED"
            css_class = "key-locked"

        html += f"""
            <div class="key-item">
                <span>{key}</span>
                <span class="{css_class}">{status}</span>
            </div>
        """

    html += """
        </div>
    </body>
    </html>
    """

    st.components.v1.html(
    html,
    height=350,
    scrolling=False,
    tab_index=None
)

def progress_bar():

    completed_rooms = sum([
        st.session_state.room1_cleared,
        st.session_state.room2_cleared,
        st.session_state.room3_cleared,
        st.session_state.room4_cleared
    ])

    completed_questions = (completed_rooms * 3) + st.session_state.question_number

    progress = min(completed_questions / 12, 1.0)

    st.markdown("### ✦ ESCAPE PROGRESS")

    st.progress(
        progress,
        text=f"{completed_questions}/12 CHALLENGES COMPLETED"
    )

# ==========================================
# HOMEPAGE
# ==========================================


def home_page():

    design()

    st.write("")
    st.write("")

    # ==========================================
    # MAIN TITLE
    # ==========================================

    st.markdown("""
        <div class="main-title">THE LOCKED CLASSROOM</div>
        <div class="subtitle">A Differential Calculus Escape Game</div>
        <div class="subtitle" style="font-size:18px;letter-spacing:3px">
            FOUR ROOMS. TWELVE CHALLENGES. ONE WAY OUT.
        </div>
        <div class="gold-line"></div>
    """, unsafe_allow_html=True)

    # ==========================================
    # OBJECTIVE
    # ==========================================

    left, center, right = st.columns([1, 5, 1])

    with center:
        with st.container(border=True):

            st.markdown(
                '<div class="section-title" style="text-align:center">OBJECTIVE</div>',
                unsafe_allow_html=True
            )

            st.write("")

            st.markdown(
                '<div class="story-text" style="text-align:center">'
                'Solve Differential Calculus challenges to escape the locked classroom.'
                '<br>Can you complete all four rooms before time runs out?'
                '</div>',
                unsafe_allow_html=True
            )

    st.write("")

    # ==========================================
    # TRIGGER WARNING
    # ==========================================

        # ==========================================
    # TRIGGER WARNING
    # ==========================================

    st.write("")

    with st.container(border=True):

        st.markdown(
            "<h4 style='text-align:center; color:#D98B80;'>"
            "⚠️ CONTENT WARNING"
            "</h4>",
            unsafe_allow_html=True
        )

        st.markdown(
            "This game contains sudden visual jumpscares, "
            "unexpected horror imagery, and loud sound effects."
        )

        st.markdown(
            "Players sensitive to sudden scares, flashing visuals, "
            "or loud sounds should take caution before playing."
        )

        st.caption("PLAYER DISCRETION IS ADVISED.")

    st.write("")
    
    # ==========================================
    # MAIN BUTTONS
    # ==========================================

    left, play, gap, instructions, right = st.columns(
        [1.5, 2.5, 0.3, 2.5, 1.5]
    )

    with play:
        if st.button("PLAY", type="primary", use_container_width=True):
            st.session_state.page = "story"
            st.rerun()

    with instructions:
        if st.button("HOW TO PLAY", type="secondary", use_container_width=True):
            st.session_state.page = "instructions"
            st.rerun()

    # ==========================================
    # FOOTER
    # ==========================================

    st.markdown(
        '<div class="subtitle" style="font-size:17px;margin-top:40px">'
        'THINK CAREFULLY. SOLVE WISELY. ESCAPE.'
        '</div>',
        unsafe_allow_html=True
    )

# ==========================================
# STORY PAGE
# ==========================================

def story_page():

    design()

    header(
        "THE LOCKED CLASSROOM",
        "THE STORY",
        "An escape room adventure"
    )

    st.markdown("### THE CLASSROOM WAS NEVER SUPPOSED TO BE FOUND...")

    st.write(
        "While exploring an abandoned school building, "
        "you stumble upon a classroom filled with forgotten "
        "belongings and documents marked **CONFIDENTIAL**."
    )
    
    st.write(
        "Curiosity leads you inside, but the door suddenly "
        "shuts behind you. **It's locked.**"
    )
    
    st.info(
        "With no way out, you must solve the challenges, "
        "collect the keys, and uncover the secrets hidden "
        "within the classroom."
    )
    
    st.caption(
        "Something happened here. And the truth is buried "
        "in its forgotten records."
    )

    st.markdown("### FOUR AREAS. FOUR CHALLENGES.")
    st.caption("Click an unlocked room to continue your adventure.")

    col1, col2 = st.columns(2, gap="large")

    # ROOM 1
    with col1:
        with st.container(border=True):
            st.markdown("### 🖍️ The Blackboard")
            st.caption("Room 1 — Limits")

            if st.session_state.room1_cleared:
                st.success("COMPLETED")

            if st.button("ENTER ROOM 1 →", type="primary", use_container_width=True):
                if st.session_state.start_time is None:
                    start_game()
                else:
                    st.session_state.page = "room1"
                st.rerun()

    # ROOM 2
    with col2:
        with st.container(border=True):
            st.markdown("### 🪑 The Teacher's Desk")
            st.caption("Room 2 — Basic Derivatives (Power Rule)")

            if st.session_state.room2_cleared:
                st.success("COMPLETED")
            elif not st.session_state.room1_cleared:
                st.warning("🔒 LOCKED")

            if st.button(
                "ENTER ROOM 2 →",
                disabled=not st.session_state.room1_cleared,
                use_container_width=True
            ):
                st.session_state.page = "room2"
                st.rerun()

    # ROOM 3
    with col1:
        with st.container(border=True):
            st.markdown("### 🗄️ The Storage Cabinet")
            st.caption("Room 3 — Product, Quotient, and Chain Rules")

            if st.session_state.room3_cleared:
                st.success("COMPLETED")
            elif not st.session_state.room2_cleared:
                st.warning("🔒 LOCKED")

            if st.button(
                "ENTER ROOM 3 →",
                disabled=not st.session_state.room2_cleared,
                use_container_width=True
            ):
                st.session_state.page = "room3"
                st.rerun()

    # ROOM 4
    with col2:
        with st.container(border=True):
            st.markdown("### 🚪 The Exit Door")
            st.caption("Room 4 — Trigonometric Derivative, Exponential Function")

            if st.session_state.room4_cleared:
                st.success("COMPLETED")
            elif not st.session_state.room3_cleared:
                st.warning("🔒 LOCKED")

            if st.button(
                "ENTER ROOM 4 →",
                disabled=not st.session_state.room3_cleared,
                use_container_width=True
            ):
                st.session_state.page = "room4"
                st.rerun()

    st.write("")

    st.warning(
        "Complete each room to unlock the next one "
        "and collect all four keys."
    )

    st.markdown("### BUT REMEMBER...")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("LIVES", st.session_state.lives)
        st.caption("Every wrong answer costs one life.")

    with col2:
        st.metric("TIME PENALTY", "5 seconds")
        st.caption("Every mistake takes away precious time.")

    st.divider()

    st.markdown("### YOUR MISSION")

    st.markdown(
        "**Solve the problems. Collect the keys. Escape the classroom.**"
    )

    st.write("")

    if st.button("← BACK TO MENU", use_container_width=True):
        st.session_state.page = "home"
        st.rerun()
        
# ==========================================
# INSTRUCTIONS PAGE
# ==========================================

def instructions_page():

    design()

    header(
        "THE LOCKED CLASSROOM",
        "HOW TO PLAY",
        "Read carefully before entering."
    )

    left, center, right = st.columns([1, 5, 1])

    with center:
        with st.container(border=True):
            st.markdown(
                '<div class="section-title">YOUR OBJECTIVE</div>',
                unsafe_allow_html=True
            )

            st.markdown("""
            <div class="story-text">
                Complete all four rooms by answering three
                Differential Calculus questions in each room.
                Solve every challenge to unlock your way out.
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    st.markdown(
        '<div class="section-title" style="text-align:center">GAME RULES</div>',
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("""
            <div class="story-text">
            <b style="color:#D8B96F">01 — FOUR ROOMS</b><br>
            Complete three questions in each room.<br><br>

            <b style="color:#D8B96F">02 — THREE LIVES</b><br>
            Every incorrect answer costs one life.<br><br>

            <b style="color:#D8B96F">03 — TIME LIMIT</b><br>
            You have ten minutes to escape.
            </div>
            """, unsafe_allow_html=True)

    with col2:
        with st.container(border=True):
            st.markdown("""
            <div class="story-text">
            <b style="color:#D8B96F">04 — TWO HINTS</b><br>
            You have two hints for the entire game.<br><br>

            <b style="color:#D8B96F">05 — TIME PENALTY</b><br>
            Every wrong answer deducts five seconds.<br><br>

            <b style="color:#D8B96F">06 — GAME OVER</b><br>
            The game ends when you run out of lives or time.
            </div>
            """, unsafe_allow_html=True)

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title" style="text-align:center">'
        'YOUR FOUR DESTINATIONS</div>',
        unsafe_allow_html=True
    )

    cols = st.columns(4)

    rooms = [
        ("ROOM 01", "BLACKBOARD", "Limits"),
        ("ROOM 02", "TEACHER'S DESK", "Power Rule"),
        ("ROOM 03", "STORAGE CABINET", "Product, Quotient, Chain Rules"),
        ("ROOM 04", "EXIT DOOR", "Trigonometric Derivatives, Exponential Function")
    ]

    for col, room in zip(cols, rooms):
        with col:
            with st.container(border=True):
                st.markdown(
                    f"""
                    <div class="section-title" style="text-align:center">
                        {room[0]}
                    </div>
                    <div class="subtitle" style="font-size:17px">
                        {room[1]}
                    </div>
                    <div class="story-text" style="text-align:center">
                        {room[2]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

    st.write("")

    left, back, gap, start, right = st.columns(
        [1.5, 2.5, 0.3, 2.5, 1.5]
    )

    with back:
        if st.button("BACK TO MENU", use_container_width=True):
            st.session_state.page = "home"
            st.rerun()

    with start:
        if st.button(
            "START GAME →",
            type="primary",
            use_container_width=True
        ):
            st.session_state.page="story"
            st.rerun()


def game_over_screen():

    # COUNT UNIQUE CORRECTLY COMPLETED CHALLENGES
    completed_challenges = len({
        (item["room"], item["challenge"])
        for item in st.session_state.answer_history
        if item["is_correct"]
    })

    files_collected = len(st.session_state.secret_files)
    wrong_answers = st.session_state.wrong_answers

    st.html("""
    <style>

    .gameover-container {
        background:
            radial-gradient(
                circle at center,
                rgba(130, 0, 0, 0.25),
                transparent 65%
            ),
            linear-gradient(180deg, #160909, #080404);

        border: 3px double #713333;
        outline: 1px solid #432020;
        outline-offset: 6px;

        padding: 55px 25px;
        margin: 25px 0;
        text-align: center;

        box-shadow:
            inset 0 0 50px rgba(0,0,0,0.8),
            0 0 30px rgba(120,0,0,0.15);
    }

    .gameover-label {
        color: #B77A72;
        font-family: Cinzel, serif;
        font-size: 13px;
        letter-spacing: 6px;
        font-weight: bold;
    }

    .gameover-title {
        color: #B51F1F;
        font-family: Cinzel, serif;
        font-size: clamp(42px, 7vw, 76px);
        font-weight: 900;
        letter-spacing: 7px;
        margin: 15px 0;

        text-shadow:
            0 0 10px rgba(180,0,0,0.7),
            0 0 35px rgba(120,0,0,0.5);
    }

    .gameover-subtitle {
        color: #D1BDB5;
        font-family: 'Cormorant Garamond', serif;
        font-size: 23px;
        font-style: italic;
    }

    .gameover-line {
        width: 180px;
        height: 1px;
        background: #783333;
        margin: 30px auto;
    }

    .gameover-message {
        color: #A99A94;
        font-family: 'Cormorant Garamond', serif;
        font-size: 19px;
        line-height: 1.7;
    }

    .gameover-stat {
        background: rgba(65, 20, 20, 0.45);
        border: 1px solid rgba(150, 60, 60, 0.4);
        border-radius: 8px;
        padding: 20px 10px;
        text-align: center;
    }

    .gameover-stat-value {
        color: #F0DCD4;
        font-family: Cinzel, serif;
        font-size: 29px;
        font-weight: bold;
    }

    .gameover-stat-label {
        color: #B68C8C;
        font-size: 11px;
        letter-spacing: 2px;
        margin-top: 8px;
    }

    </style>

    <div class="gameover-container">

        <div class="gameover-label">
            CLASSROOM 204 — INCIDENT REPORT
        </div>

        <div class="gameover-title">
            GAME OVER
        </div>

        <div class="gameover-subtitle">
            You were never meant to leave this classroom.
        </div>

        <div class="gameover-line"></div>

        <div class="gameover-message">
            Your attempt has come to an end.<br>
            The classroom remains locked.<br>
            Perhaps another attempt will reveal the way out.
        </div>

    </div>
    """)

    # PLAYER STATISTICS
    col1, col2, col3 = st.columns(3)

    with col1:
        st.html(f"""
        <div class="gameover-stat">
            <div class="gameover-stat-value">
                {completed_challenges}/12
            </div>
            <div class="gameover-stat-label">
                CHALLENGES CLEARED
            </div>
        </div>
        """)

    with col2:
        st.html(f"""
        <div class="gameover-stat">
            <div class="gameover-stat-value">
                {files_collected}/4
            </div>
            <div class="gameover-stat-label">
                FILES COLLECTED
            </div>
        </div>
        """)

    with col3:
        st.html(f"""
        <div class="gameover-stat">
            <div class="gameover-stat-value">
                {wrong_answers}
            </div>
            <div class="gameover-stat-label">
                WRONG ANSWERS
            </div>
        </div>
        """)

    st.write("")

    # GAME OVER BUTTONS
    left, right = st.columns(2)

    with left:
        if st.button(
            "↻ TRY AGAIN",
            key="gameover_retry",
            type="primary",
            use_container_width=True
        ):
            start_game()
            st.rerun()

    with right:
        if st.button(
            "⌂ RETURN TO MAIN MENU",
            key="gameover_menu",
            use_container_width=True
        ):
            reset_game()
            st.session_state.page = "home"
            st.rerun()
            
# ==========================================
# ROOM 1 — THE BLACKBOARD
# ==========================================

def room1():

    design()
    
    if st.session_state.get("room1_cleared", False):

        # LOAD BRONZE KEY IMAGE
        with open("bronze.png", "rb") as image_file:
            bronze = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        # COMPLETION SCREEN DESIGN
        completion_html = """
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

        .completed-room {
            background:
                radial-gradient(
                    circle at top,
                    #49351F 0%,
                    #241A12 55%,
                    #130E0A 100%
                );

            border: 3px double #C69A55;
            outline: 2px solid #634322;
            outline-offset: 5px;

            border-radius: 12px;
            padding: 45px 25px;
            margin: 25px 0;

            text-align: center;

            box-shadow:
                inset 0 0 30px rgba(0,0,0,0.8),
                0 0 25px rgba(198,154,85,0.2);
        }

        .completed-label {
            font-family: 'Cinzel', Georgia, serif;
            color: #D6AD6C;
            font-size: 17px;
            letter-spacing: 5px;
            font-weight: bold;
        }

        .completed-title {
            font-family: 'Cinzel', Georgia, serif;
            color: #FFE3A6;
            font-size: 38px;
            font-weight: 900;
            letter-spacing: 3px;
            margin: 12px 0;
            text-shadow: 0 3px 10px #000;
        }

        .completed-subtitle {
            color: #C7B18E;
            font-size: 15px;
            letter-spacing: 1px;
        }

        .bronze-key {
            margin: 25px 0 10px 0;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .key-image {
            width: 220px;
            height: auto;
            display: block;
            object-fit: contain;

            filter: drop-shadow(
                0 0 15px rgba(255,190,75,0.5)
            );
        }

        .key-title {
            font-family: 'Cinzel', Georgia, serif;
            color: #E9BE73;
            font-size: 23px;
            font-weight: 900;
            letter-spacing: 2px;
        }

        .completed-progress {
            display: inline-block;
            margin-top: 25px;
            padding: 12px 25px;

            border: 1px solid #89663D;
            background: rgba(0,0,0,0.3);
            border-radius: 6px;

            color: #E8D1A8;
            font-family: 'Cinzel', Georgia, serif;
            font-size: 14px;
            letter-spacing: 2px;
        }

        </style>

        <div class="completed-room">

            <div class="completed-label">
                CHAPTER 01
            </div>

            <div class="completed-title">
                CLASSROOM CLEARED
            </div>

            <div class="completed-subtitle">
                THE BLACKBOARD — LIMITS
            </div>

            <div class="bronze-key">
                <img
                    src="BRONZE_IMAGE_HERE"
                    class="key-image"
                >
            </div>

            <div class="key-title">
                BRONZE KEY ACQUIRED
            </div>

            <div class="completed-subtitle">
                The secrets of the classroom have been uncovered.
            </div>

            <div class="completed-progress">
                3 / 3 CHALLENGES COMPLETED
            </div>

        </div>
        """

        # INSERT THE ACTUAL IMAGE DATA
        completion_html = completion_html.replace(
            "BRONZE_IMAGE_HERE",
            "data:image/png;base64," + bronze
        )

        st.html(completion_html)

        # RETURN BUTTON DESIGN
        st.html("""
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

        div[class*="st-key-room1_completed_return"] button {

            background: linear-gradient(
                180deg,
                #D9B36C,
                #94652D,
                #583716
            ) !important;

            color: #FFF1D0 !important;
            border: 2px solid #F1D49B !important;
            border-radius: 7px !important;

            min-height: 60px !important;

            font-family: 'Cinzel', Georgia, serif !important;
            font-size: 18px !important;
            font-weight: 900 !important;
            letter-spacing: 2px !important;

            box-shadow:
                0 0 0 3px #352316,
                inset 0 2px 5px #FFE2A4,
                0 0 15px rgba(220,170,90,0.3) !important;

            transition: all 0.25s ease !important;
        }

        div[class*="st-key-room1_completed_return"] button:hover {
            filter: brightness(1.2) !important;
            transform: translateY(-3px) !important;
        }

        </style>
        """)

        # RETURN TO STORY BUTTON
        _, center, _ = st.columns([1, 2, 1])

        with center:

            if st.button(
                "RETURN TO STORY",
                key="room1_completed_return",
                use_container_width=True
            ):

                st.session_state.page = "story"
                st.rerun()

        st.stop()



    header(
        "ROOM 01",
        "THE BLACKBOARD",
        "The first challenge — Limits"
    )

    # INITIALIZE CLASSROOM OBJECT
    if "current_object" not in st.session_state:
        st.session_state.current_object = None

    # GAME OVER
    if st.session_state.game_over:

            game_over_screen()
            reset_game()
            st.session_state.page = "home"
            st.rerun()

        return

    # GAME STATUS
    game_status()
    progress_bar()
    floating_notification()
    key_inventory()

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    
   
    # ==========================================
    # CLASSROOM EXPLORATION
    # ==========================================

    if st.session_state.current_object is None:

        st.markdown("### 🔎 EXPLORE THE CLASSROOM")
        st.write("Investigate the objects to uncover hidden challenges.")

        q = st.session_state.question_number

        # BUTTON DESIGN
        
        st.markdown("""
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

        /* =====================================
           BASE BUTTON DESIGN - AVAILABLE (RED)
        ===================================== */

        div[class*="st-key-explore_blackboard"] button,
        div[class*="st-key-explore_notebook"] button,
        div[class*="st-key-explore_notes"] button {

            background: linear-gradient(
                180deg,
                #FF7545 0%,
                #D52D12 45%,
                #761204 100%
            ) !important;

            background-color: #B51F08 !important;
            color: #FFF0D0 !important;

            border: 3px double #E6AD65 !important;
            border-radius: 8px !important;

            height: 175px !important;
            min-height: 175px !important;

            font-family: 'Cinzel', Georgia, serif !important;
            font-size: 29px !important;
            font-weight: 900 !important;
            letter-spacing: 2px !important;

            box-shadow:
                0 0 0 3px #302016,
                0 0 0 5px #89633B,
                inset 0 2px 5px #FFD58A,
                inset 0 -5px 8px #4A1300,
                0 0 15px rgba(255,75,0,0.45) !important;

            transition: all 0.25s ease !important;
        }

        /* =====================================
           LOCKED BUTTON - DARK
        ===================================== */

        div[class*="st-key-explore_blackboard"] button:disabled,
        div[class*="st-key-explore_notebook"] button:disabled,
        div[class*="st-key-explore_notes"] button:disabled {

            background: linear-gradient(
                180deg,
                #51433A,
                #29201B,
                #17110E
            ) !important;

            background-color: #29201B !important;
            color: #A99B87 !important;

            border-color: #62513D !important;

            opacity: 0.7 !important;
            filter: grayscale(0.5) !important;
        }

        /* =====================================
           HOVER EFFECT
        ===================================== */

        div[class*="st-key-explore_blackboard"] button:not(:disabled):hover,
        div[class*="st-key-explore_notebook"] button:not(:disabled):hover,
        div[class*="st-key-explore_notes"] button:not(:disabled):hover {

            filter: brightness(1.25) !important;
            transform: translateY(-4px) !important;

            box-shadow:
                0 0 0 3px #302016,
                0 0 0 5px #E6AD65,
                inset 0 2px 5px #FFD58A,
                0 0 22px rgba(255,150,50,0.7) !important;
        }

        </style>
        """, unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3, gap="large")

        # BLACKBOARD
        with col1:

            completed = q >= 1

            if st.button(
                "🖍️  BLACKBOARD",
                type="secondary",
                use_container_width=True,
                key="explore_blackboard"
            ):
                if completed:
                    st.info("You have already completed this challenge.")
                else:
                    st.session_state.current_object = "blackboard"
                    st.rerun()

            if completed:
                st.caption("✓ COMPLETED")
            else:
                st.caption("● AVAILABLE")

        # OLD NOTEBOOK
        with col2:

            completed = q >= 2
            locked = q < 1

            if st.button(
                "📓  OLD NOTEBOOK",
                type="secondary",
                disabled=locked,
                use_container_width=True,
                key="explore_notebook"
            ):
                if completed:
                    st.info("You have already completed this challenge.")
                else:
                    st.session_state.current_object = "notebook"
                    st.rerun()

            if completed:
                st.caption("✓ COMPLETED")
            elif locked:
                st.caption("🔒 LOCKED")
            else:
                st.caption("● AVAILABLE")

        # WALL NOTES
        with col3:

            completed = q >= 3
            locked = q < 2

            if st.button(
                "📌  WALL NOTES",
                type="secondary",
                disabled=locked,
                use_container_width=True,
                key="explore_notes"
            ):
                if completed:
                    st.info("You have already completed this challenge.")
                else:
                    st.session_state.current_object = "notes"
                    st.rerun()

            if completed:
                st.caption("✓ COMPLETED")
            elif locked:
                st.caption("🔒 LOCKED")
            else:
                st.caption("● AVAILABLE")

    
                # ==========================================
        # SECRET FILE — ROOM 1
        # ==========================================

        st.markdown(
            '<div class="gold-line"></div>',
            unsafe_allow_html=True
        )

        st.markdown("### 📁 UNIDENTIFIED DOCUMENT")

        st.caption(
            "An old incident report appears to have been left near the blackboard."
        )

        if st.button(
            "🔍 DISCOVER FILE 001",
            key="discover_file_001",
            use_container_width=True
        ):
            st.session_state.current_secret_file = "file_001"
            st.session_state.page = "secret_file"
            st.rerun()

    # ==========================================
    # CHALLENGE 1 — BLACKBOARD
    # ==========================================

    elif st.session_state.current_object == "blackboard":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">CHALLENGE 1 OF 3</div>',
                unsafe_allow_html=True
            )

            st.markdown("### 🖍️ Blackboard")

            st.write("Find the limit:")

            st.latex(r"\lim_{x\to2}(3x+4)")

            answer = st.text_input(
                "YOUR ANSWER",
                key="answer1"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    type="primary",
                    use_container_width=True
                ):

                    is_correct = answer.strip() == "10"

                    save_attempt(
                        "ROOM 1 - BLACKBOARD",
                        1,
                        r"\lim_{x\to2}(3x+4)",
                        answer,
                        "10",
                        is_correct
                    )
                    
                    trigger_jumpscare(is_correct)

                    if is_correct:

                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:

                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:

                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:

                        use_hint(
                            "Substitute x = 2 into the expression."
                        )

                    st.rerun()

    # ==========================================
    # CHALLENGE 2 — TEACHER'S DESK
    # ==========================================

    elif st.session_state.current_object == "notebook":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">CHALLENGE 2 OF 3</div>',
                unsafe_allow_html=True
            )

            st.markdown("### 📓 Old Notebook")

            st.write("Evaluate the following limit:")

            st.latex(r"\lim_{x\to2}\frac{x^2-4}{x-2}")

            answer = st.text_input(
                "YOUR ANSWER",
                key="answer2"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    type="primary",
                    use_container_width=True
                ):

                    is_correct = answer.strip() == "4"

                    save_attempt(
                        "ROOM 1 - BLACKBOARD",
                        2,
                        r"\lim_{x\to2}\frac{x^2-4}{x-2}",
                        answer,
                        "4",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:

                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:

                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:

                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:

                        use_hint(
                            "Factor the numerator into (x - 2)(x + 2)."
                        )

                    st.rerun()

    # ==========================================
    # CHALLENGE 3 — WALL NOTES
    # ==========================================

    elif st.session_state.current_object == "notes":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">CHALLENGE 3 OF 3</div>',
                unsafe_allow_html=True
            )

            st.markdown("### 📌 Wall Notes")

            st.write("Find the limit:")

            st.latex(r"\lim_{x\to1}\frac{x^2+3x-4}{x-1}")

            answer = st.text_input(
                "YOUR ANSWER",
                key="answer3"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    type="primary",
                    use_container_width=True
                ):

                    is_correct = answer.strip() == "5"

                    save_attempt(
                        "ROOM 1 - BLACKBOARD",
                        3,
                        r"\lim_{x\to1}\frac{x^2+3x-4}{x-1}",
                        answer,
                        "5",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:

                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:

                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:

                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:

                        use_hint(
                            "Factor the numerator into (x - 1)(x + 4)."
                        )

                    st.rerun()

    # ==========================================
    # FEEDBACK
    # ==========================================

    if st.session_state.feedback == "correct":

        st.success("Correct! You solved the challenge.")

        if st.button("CONTINUE", type="primary"):

            st.session_state.notification = ""
            st.session_state.notification_type = ""

            st.session_state.question_number += 1
            st.session_state.feedback = ""
            st.session_state.hint_message = ""
            st.session_state.hint_used_this_question = False

            # RETURN TO CLASSROOM EXPLORATION
            st.session_state.current_object = None

            # ROOM COMPLETED
            if st.session_state.question_number == 3:

                st.session_state.room1_cleared = True

                # COLLECT BRONZE KEY
                if "Bronze Key" not in st.session_state.keys_collected:

                    st.session_state.keys_collected.append("Bronze Key")

                st.session_state.notification = "🔑 BRONZE KEY COLLECTED!"
                st.session_state.notification_type = "warning"

                st.session_state.question_number = 0
                st.session_state.page = "story"

            st.rerun()

    elif st.session_state.feedback == "wrong":

        st.error("Incorrect! One life and five seconds deducted.")

        st.session_state.feedback = ""

        if st.session_state.game_over:
            st.rerun()

    # ==========================================
    # HINT MESSAGE
    # ==========================================

    if st.session_state.hint_message:

        st.info(st.session_state.hint_message)

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    display_jumpscare()


# ==========================================
# ROOM 2 — THE TEACHER'S DESK
# ==========================================

def room2():

    design()

    # ==========================================
    # ROOM 2 COMPLETION SCREEN
    # ==========================================

    if st.session_state.get("room2_cleared", False):

        # LOAD SILVER KEY IMAGE
        with open("silver.png", "rb") as image_file:
            silver = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        # COMPLETION SCREEN DESIGN
        completion_html = """
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

        .completed-room {
            background:
                radial-gradient(
                    circle at top,
                    #49351F 0%,
                    #241A12 55%,
                    #130E0A 100%
                );

            border: 3px double #C69A55;
            outline: 2px solid #634322;
            outline-offset: 5px;

            border-radius: 12px;
            padding: 45px 25px;
            margin: 25px 0;

            text-align: center;

            box-shadow:
                inset 0 0 30px rgba(0,0,0,0.8),
                0 0 25px rgba(198,154,85,0.2);
        }

        .completed-label {
            font-family: 'Cinzel', Georgia, serif;
            color: #D6AD6C;
            font-size: 17px;
            letter-spacing: 5px;
            font-weight: bold;
        }

        .completed-title {
            font-family: 'Cinzel', Georgia, serif;
            color: #FFE3A6;
            font-size: 38px;
            font-weight: 900;
            letter-spacing: 3px;
            margin: 12px 0;
            text-shadow: 0 3px 10px #000;
        }

        .completed-subtitle {
            color: #C7B18E;
            font-size: 15px;
            letter-spacing: 1px;
        }

        .silver-key {
            margin: 25px 0 10px 0;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .key-image {
            width: 220px;
            height: auto;
            display: block;
            object-fit: contain;

            filter: drop-shadow(
                0 0 15px rgba(190,215,255,0.5)
            );
        }

        .key-title {
            font-family: 'Cinzel', Georgia, serif;
            color: #DCE8F5;
            font-size: 23px;
            font-weight: 900;
            letter-spacing: 2px;
        }

        .completed-progress {
            display: inline-block;
            margin-top: 25px;
            padding: 12px 25px;

            border: 1px solid #89663D;
            background: rgba(0,0,0,0.3);
            border-radius: 6px;

            color: #E8D1A8;
            font-family: 'Cinzel', Georgia, serif;
            font-size: 14px;
            letter-spacing: 2px;
        }

        </style>

        <div class="completed-room">

            <div class="completed-label">
                CHAPTER 02
            </div>

            <div class="completed-title">
                CLASSROOM CLEARED
            </div>

            <div class="completed-subtitle">
                THE TEACHER'S DESK — BASIC DERIVATIVES
            </div>

            <div class="silver-key">
                <img
                    src="SILVER_IMAGE_HERE"
                    class="key-image"
                >
            </div>

            <div class="key-title">
                SILVER KEY ACQUIRED
            </div>

            <div class="completed-subtitle">
                The knowledge hidden within the desk has been uncovered.
            </div>

            <div class="completed-progress">
                3 / 3 CHALLENGES COMPLETED
            </div>

        </div>
        """

        # INSERT THE ACTUAL IMAGE DATA
        completion_html = completion_html.replace(
            "SILVER_IMAGE_HERE",
            "data:image/png;base64," + silver
        )

        st.html(completion_html)

        # RETURN BUTTON DESIGN
        st.html("""
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

        div[class*="st-key-room2_completed_return"] button {

            background: linear-gradient(
                180deg,
                #D9B36C,
                #94652D,
                #583716
            ) !important;

            color: #FFF1D0 !important;
            border: 2px solid #F1D49B !important;
            border-radius: 7px !important;

            min-height: 60px !important;

            font-family: 'Cinzel', Georgia, serif !important;
            font-size: 18px !important;
            font-weight: 900 !important;
            letter-spacing: 2px !important;

            box-shadow:
                0 0 0 3px #352316,
                inset 0 2px 5px #FFE2A4,
                0 0 15px rgba(220,170,90,0.3) !important;

            transition: all 0.25s ease !important;
        }

        div[class*="st-key-room2_completed_return"] button:hover {
            filter: brightness(1.2) !important;
            transform: translateY(-3px) !important;
        }

        </style>
        """)

        # RETURN TO STORY BUTTON
        _, center, _ = st.columns([1, 2, 1])

        with center:

            if st.button(
                "RETURN TO STORY",
                key="room2_completed_return",
                use_container_width=True
            ):

                st.session_state.page = "story"
                st.rerun()

        st.stop()

    # ==========================================
    # INITIALIZE ROOM STATE
    # ==========================================

    if "room2_object" not in st.session_state:
        st.session_state.room2_object = None

    header(
        "ROOM 02",
        "THE TEACHER'S DESK",
        "The second challenge — Basic Derivatives"
    )

    if st.session_state.game_over:

        st.error("GAME OVER! You ran out of lives or time.")

        if st.button("RETURN TO MENU", key="r2_gameover_menu"):
            reset_game()
            st.session_state.page = "home"
            st.rerun()

        return

    game_status()
    progress_bar()
    floating_notification()
    key_inventory()

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    # ==========================================
    # DRAWER BUTTON DESIGN
    # ==========================================

    st.markdown(
        """
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

        div[class*="st-key-r2_drawer"] button {

            min-height:115px !important;
            border-radius:10px !important;
            border:3px double #C69A55 !important;

            font-family:'Cinzel', Georgia, serif !important;
            font-size:19px !important;
            font-weight:900 !important;
            letter-spacing:1px !important;

            box-shadow:
                inset 0 2px 5px rgba(255,255,255,0.12),
                inset 0 -5px 10px rgba(0,0,0,0.35),
                0 5px 12px rgba(0,0,0,0.4) !important;

            transition:all 0.25s ease !important;
        }

        div[class*="st-key-r2_drawer"] button[kind="primary"] {

            background:linear-gradient(
                145deg,
                #A52D24,
                #762019,
                #48130F
            ) !important;

            color:#FFE5C2 !important;
            border-color:#D9A45B !important;
        }

        div[class*="st-key-r2_drawer"] button:disabled {

            background:linear-gradient(
                145deg,
                #39302A,
                #211B17
            ) !important;

            color:#887B6A !important;
            border-color:#67513A !important;
            opacity:0.75 !important;
        }

        div[class*="st-key-r2_drawer"] button:not(:disabled):hover {

            transform:translateY(-4px) !important;

            box-shadow:
                0 0 15px rgba(205,155,78,0.4),
                inset 0 2px 5px rgba(255,255,255,0.2) !important;
        }

        </style>
        """,
        unsafe_allow_html=True
    )

    # ==========================================
    # DRAWER SELECTION
    # ==========================================

    if st.session_state.room2_object is None:

        q = st.session_state.question_number

        st.markdown(
            """
            <h2 style="
                text-align:center;
                font-family:'Cinzel', Georgia, serif;
                color:#E5C58B;
                letter-spacing:3px;
                font-size:27px;
                margin:25px 0;
            ">
                THE TEACHER'S DESK
            </h2>
            """,
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            label1 = "✓ DRAWER 01" if q >= 1 else "DRAWER 01"

            if st.button(
                label1,
                key="r2_drawer1",
                type="primary",
                use_container_width=True
            ):

                if q == 0:
                    st.session_state.room2_object = "drawer1"
                    st.rerun()

                else:
                    st.info("You have already completed this drawer.")

        with col2:

            if q >= 2:
                label2 = "✓ DRAWER 02"
            elif q < 1:
                label2 = "🔒 DRAWER 02"
            else:
                label2 = "DRAWER 02"

            if st.button(
                label2,
                key="r2_drawer2",
                type="primary" if q >= 1 else "secondary",
                disabled=q < 1,
                use_container_width=True
            ):

                if q == 1:
                    st.session_state.room2_object = "drawer2"
                    st.rerun()

                else:
                    st.info("You have already completed this drawer.")

        with col3:

            if q >= 3:
                label3 = "✓ DRAWER 03"
            elif q < 2:
                label3 = "🔒 DRAWER 03"
            else:
                label3 = "DRAWER 03"

            if st.button(
                label3,
                key="r2_drawer3",
                type="primary" if q >= 2 else "secondary",
                disabled=q < 2,
                use_container_width=True
            ):

                if q == 2:
                    st.session_state.room2_object = "drawer3"
                    st.rerun()

                else:
                    st.info("You have already completed this drawer.")

            # ==========================================
        # SECRET FILE — ROOM 2
        # ==========================================

        st.markdown(
            '<div class="gold-line"></div>',
            unsafe_allow_html=True
        )

        st.markdown("### 📁 UNIDENTIFIED DOCUMENT")

        st.caption(
            "A personal journal appears to be hidden among the teacher's belongings."
        )

        if st.button(
            "🔍 DISCOVER FILE 002",
            key="discover_file_002",
            use_container_width=True
        ):
            st.session_state.current_secret_file = "file_002"
            st.session_state.page = "secret_file"
            st.rerun()

    # ==========================================
    # CHALLENGE 1 — POWER RULE
    # ==========================================

    elif st.session_state.room2_object == "drawer1" and st.session_state.question_number == 0:

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">DRAWER 1 OF 3 — POWER RULE</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")
            st.latex(r"f(x) = 4x^3")

            answer = st.text_input(
                "YOUR ANSWER (e.g. 2x^2)",
                key="r2_answer1"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    key="r2_submit1",
                    type="primary",
                    use_container_width=True
                ):

                    normalized = answer.replace(" ", "").replace("**", "^").replace("*", "").lower()
                    is_correct = normalized == "12x^2"

                    save_attempt(
                        "ROOM 2 - TEACHER'S DESK",
                        1,
                        "f(x) = 4x^3",
                        answer,
                        "12x^2",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:
                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:
                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    key="r2_hint1",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:
                        st.session_state.hint_message = "You can only use a hint once per challenge!"

                    else:
                        use_hint(
                            "Apply the Power Rule: bring down the exponent 3, multiply by 4, and subtract 1 from the exponent."
                        )

                    st.rerun()

    # ==========================================
    # CHALLENGE 2 — SUM AND DIFFERENCE RULES
    # ==========================================

    elif st.session_state.room2_object == "drawer2" and st.session_state.question_number == 1:

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">DRAWER 2 OF 3 — SUM & DIFFERENCE RULES</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")
            st.latex(r"f(x) = 5x^2 - 3x + 7")

            answer = st.text_input(
                "YOUR ANSWER",
                key="r2_answer2"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    key="r2_submit2",
                    type="primary",
                    use_container_width=True
                ):

                    normalized = answer.replace(" ", "").replace("**", "^").replace("*", "").lower()
                    is_correct = normalized == "10x-3"

                    save_attempt(
                        "ROOM 2 - TEACHER'S DESK",
                        2,
                        "f(x) = 5x^2 - 3x + 7",
                        answer,
                        "10x-3",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:
                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:
                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    key="r2_hint2",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:
                        st.session_state.hint_message = "You can only use a hint once per challenge!"

                    else:
                        use_hint(
                            "Differentiate each term separately. Remember that the derivative of a constant (7) is 0."
                        )

                    st.rerun()

    # ==========================================
    # CHALLENGE 3 — COMBINATION OF BASIC RULES
    # ==========================================

    elif st.session_state.room2_object == "drawer3" and st.session_state.question_number == 2:

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">DRAWER 3 OF 3 — COMBINATION OF BASIC RULES</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")
            st.latex(r"f(x) = 10x^4 + 9x^3 + 4x^2 + x + 67")

            answer = st.text_input(
                "YOUR ANSWER",
                key="r2_answer3"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    key="r2_submit3",
                    type="primary",
                    use_container_width=True
                ):

                    normalized = answer.replace(" ", "").replace("**", "^").replace("*", "").lower()
                    is_correct = normalized == "40x^3+27x^2+8x+1"

                    save_attempt(
                        "ROOM 2 - TEACHER'S DESK",
                        3,
                        "f(x) = 10x^4 + 9x^3 + 4x^2 + x + 67",
                        answer,
                        "40x^3+27x^2+8x+1",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:
                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:
                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    key="r2_hint3",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:
                        st.session_state.hint_message = "You can only use a hint once per challenge!"

                    else:
                        use_hint(
                            "Apply the Power Rule to each term: the derivative of x is 1, and the derivative of 67 is 0."
                        )

                    st.rerun()

    # ==========================================
    # RETURN TO DRAWERS
    # ==========================================

    if st.session_state.room2_object is not None:

        if st.button("← BACK TO DRAWERS", key="r2_back_to_drawers"):

            if st.session_state.feedback == "correct":
                st.warning("Press CONTINUE first to save your progress.")

            else:
                st.session_state.room2_object = None
                st.rerun()

    # ==========================================
    # FEEDBACK
    # ==========================================

    if st.session_state.feedback == "correct":

        st.success("Correct! You solved the challenge.")

        if st.button("CONTINUE", key="r2_continue", type="primary"):

            st.session_state.notification = ""
            st.session_state.notification_type = ""

            st.session_state.question_number += 1
            st.session_state.feedback = ""
            st.session_state.hint_message = ""
            st.session_state.hint_used_this_question = False
            st.session_state.room2_object = None

            if st.session_state.question_number == 3:

                st.session_state.room2_cleared = True

                if "Silver Key" not in st.session_state.keys_collected:
                    st.session_state.keys_collected.append("Silver Key")

                st.session_state.notification = "🔑 SILVER KEY COLLECTED!"
                st.session_state.notification_type = "warning"

                st.session_state.question_number = 0
                st.session_state.page = "story"

            st.rerun()

    elif st.session_state.feedback == "wrong":

        st.error("Incorrect! One life and five seconds deducted.")

        st.session_state.feedback = ""

        if st.session_state.game_over:
            st.rerun()

    # ==========================================
    # HINT MESSAGE
    # ==========================================

    if st.session_state.hint_message:
        st.info(st.session_state.hint_message)

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)
    display_jumpscare()
   
def room3():

    design()
    
    # INITIALIZE ROOM 3 STATES
    if "room3_object" not in st.session_state:
        st.session_state.room3_object = None

    if "room3_completed" not in st.session_state:
        st.session_state.room3_completed = []

    # ROOM 3 COMPLETION SCREEN
    # Only appears when the player enters Room 3 again.
    if st.session_state.get("room3_cleared", False):

        with open("gold.png", "rb") as image_file:
            gold = base64.b64encode(image_file.read()).decode("utf-8")

        completion_html = """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

        .completed-room {
            background: radial-gradient(circle at top, #49351F 0%, #241A12 55%, #130E0A 100%);
            border: 3px double #C69A45;
            border-radius: 18px;
            padding: 35px 20px;
            text-align: center;
            box-shadow: 0 0 25px rgba(198,154,69,0.25);
            margin-top: 15px;
            margin-bottom: 20px;
        }

        .completed-room .chapter {
            color: #D6B56D;
            font-family: 'Cinzel', serif;
            font-size: 15px;
            font-weight: 700;
            letter-spacing: 5px;
        }

        .completed-room .main-title {
            color: #F4D58D;
            font-family: 'Cinzel', serif;
            font-size: 35px;
            font-weight: 900;
            margin: 12px 0;
        }

        .completed-room .room-name {
            color: #D9C39A;
            font-family: 'Cinzel', serif;
            font-size: 17px;
            font-weight: 700;
            margin-bottom: 20px;
        }

        .completed-room .key-image {
            width: 220px;
            max-width: 75%;
            margin: 10px auto;
            filter: drop-shadow(0 0 18px rgba(255,190,65,0.45));
        }

        .completed-room .key-title {
            color: #E7BD60;
            font-family: 'Cinzel', serif;
            font-size: 25px;
            font-weight: 900;
            margin-top: 12px;
        }

        .completed-room .description {
            color: #E2D3B8;
            font-size: 15px;
            margin-top: 12px;
        }

        .completed-room .progress-text {
            color: #D6B56D;
            font-family: 'Cinzel', serif;
            font-weight: 800;
            font-size: 14px;
            letter-spacing: 2px;
            margin-top: 25px;
        }
        </style>

        <div class="completed-room">
            <div class="chapter">CHAPTER 03</div>
            <div class="main-title">CLASSROOM CLEARED</div>
            <div class="room-name">
                THE LIBRARY — PRODUCT, QUOTIENT & CHAIN RULES
            </div>
            <img class="key-image" src="GOLD_IMAGE_HERE">
            <div class="key-title">GOLD KEY ACQUIRED</div>
            <div class="description">
                The secrets hidden within the library have been uncovered.
            </div>
            <div class="progress-text">
                3 / 3 CHALLENGES COMPLETED
            </div>
        </div>
        """

        completion_html = completion_html.replace(
            "GOLD_IMAGE_HERE",
            "data:image/png;base64," + gold
        )

        st.html(completion_html)

        st.html("""
        <style>
        div[class*="st-key-room3_completed_return"] button {
            background: linear-gradient(135deg, #D5A744, #8C5D1C) !important;
            color: #211609 !important;
            border: 2px solid #F0D18A !important;
            border-radius: 12px !important;
            font-family: 'Cinzel', serif !important;
            font-weight: 900 !important;
            letter-spacing: 2px !important;
            min-height: 52px !important;
        }

        div[class*="st-key-room3_completed_return"] button:hover {
            background: linear-gradient(135deg, #F0D18A, #C18A2D) !important;
            border-color: #FFF0C2 !important;
        }
        </style>
        """)

        _, center, _ = st.columns([1, 2, 1])

        with center:
            if st.button(
                "RETURN TO STORY",
                key="room3_completed_return",
                use_container_width=True
            ):
                st.session_state.page = "story"
                st.rerun()

        st.stop()

    # ROOM DESIGN

    header(
        "ROOM 03",
        "THE LIBRARY",
        "The third challenge — Product, Quotient & Chain Rules"
    )

    # GAME OVER CHECK
    if st.session_state.game_over:

        st.error("GAME OVER! You ran out of lives or time.")

        if st.button("RETURN TO MENU"):
            st.session_state.page = "home"
            st.rerun()

        return

    # GAME INFORMATION
    game_status()
    progress_bar()
    floating_notification()
    key_inventory()

    # SHELF BUTTON DESIGN
    st.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

    div[class*="st-key-room3_shelf"] button {
        background:
            linear-gradient(145deg, #49301E, #2B1B12 55%, #190F09) !important;
        border: 2px solid #A77B3D !important;
        border-radius: 10px !important;
        min-height: 78px !important;
        color: #F0D6A0 !important;
        font-family: 'Cinzel', serif !important;
        font-size: 16px !important;
        font-weight: 900 !important;
        letter-spacing: 1px !important;
        box-shadow:
            inset 0 1px 0 rgba(255,225,170,0.18),
            inset 0 0 0 4px rgba(198,154,69,0.08),
            0 6px 15px rgba(0,0,0,0.45) !important;
        transition: all 0.25s ease !important;
    }

    div[class*="st-key-room3_shelf"] button:hover {
        background: linear-gradient(135deg, #73502A, #3F2918, #604323) !important;
        border-color: #F0D18A !important;
        color: #FFF0C2 !important;
        box-shadow: 0 0 20px rgba(218,165,72,0.35) !important;
        transform: translateY(-3px);
    }
    </style>
    """)

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    # CHALLENGE SELECTION SCREEN
    if st.session_state.room3_object is None:

        st.markdown(
            '<div class="section-title">THE LIBRARY — SELECT A SHELF</div>',
            unsafe_allow_html=True
        )

        st.write("Choose a shelf to begin your challenge.")

        completed = st.session_state.room3_completed

        # SHELF 1 - PRODUCT RULE
        if st.button(
            "📖  SHELF I — THE PRODUCT RULE",
            key="room3_shelf1",
            use_container_width=True
        ):

            if "shelf1" in completed:
                st.warning(
                    "✓ YOU HAVE ALREADY COMPLETED THIS CHALLENGE!"
                )

            else:
                st.session_state.room3_object = "shelf1"
                st.rerun()

        # SHELF 2 - QUOTIENT RULE
        if st.button(
            "📖  SHELF II — THE QUOTIENT RULE",
            key="room3_shelf2",
            use_container_width=True
        ):

            if "shelf2" in completed:
                st.warning(
                    "✓ YOU HAVE ALREADY COMPLETED THIS CHALLENGE!"
                )

            elif "shelf1" not in completed:
                st.warning("🔒 COMPLETE SHELF I FIRST!")

            else:
                st.session_state.room3_object = "shelf2"
                st.rerun()

        # SHELF 3 - CHAIN RULE
        if st.button(
            "📖  SHELF III — THE CHAIN RULE",
            key="room3_shelf3",
            use_container_width=True
        ):

            if "shelf3" in completed:
                st.warning(
                    "✓ YOU HAVE ALREADY COMPLETED THIS CHALLENGE!"
                )

            elif "shelf2" not in completed:
                st.warning("🔒 COMPLETE SHELF II FIRST!")

            else:
                st.session_state.room3_object = "shelf3"
                st.rerun()

        st.markdown(
            '<div class="gold-line"></div>',
            unsafe_allow_html=True
        )

            # ==========================================
        # SECRET FILE — ROOM 3
        # ==========================================

        st.markdown(
            '<div class="gold-line"></div>',
            unsafe_allow_html=True
        )

        st.markdown("### 📁 CLASSIFIED DOCUMENT")

        st.caption(
            "Investigation notes have been discovered among the library's old records."
        )

        if st.button(
            "🔍 DISCOVER FILE 003",
            key="discover_file_003",
            use_container_width=True
        ):
            st.session_state.current_secret_file = "file_003"
            st.session_state.page = "secret_file"
            st.rerun()

    # CHALLENGE 1 - PRODUCT RULE
    elif st.session_state.room3_object == "shelf1":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">SHELF 1 OF 3 — PRODUCT RULE</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")
            st.latex(r"f(x) = x^2(3x + 1)")

            answer = st.text_input(
                "YOUR ANSWER",
                key="r3_answer1"
            )

            left, right = st.columns(2)

            with left:
                if st.button(
                    "SUBMIT ANSWER",
                    key="r3_submit1",
                    type="primary",
                    use_container_width=True
                ):

                    normalized_answer = (
                        answer.replace(" ", "")
                        .replace("**", "^")
                        .lower()
                    )

                    is_correct = normalized_answer in [
                        "9x^2+2x",
                        "2x+9x^2"
                    ]

                    save_attempt(
                        "ROOM 3 - LIBRARY",
                        1,
                        "f(x) = x^2(3x + 1)",
                        answer,
                        "9x^2+2x",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:
                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:
                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:
                if st.button(
                    "USE HINT",
                    key="r3_hint1",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:
                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:
                        use_hint(
                            "Product Rule: (uv)' = u'v + uv'. "
                            "Let u = x^2 and v = 3x + 1."
                        )

                    st.rerun()

    # CHALLENGE 2 - QUOTIENT RULE
    elif st.session_state.room3_object == "shelf2":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">SHELF 2 OF 3 — QUOTIENT RULE</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")
            st.latex(r"f(x) = \frac{x}{x + 1}")

            answer = st.text_input(
                "YOUR ANSWER",
                key="r3_answer2"
            )

            left, right = st.columns(2)

            with left:
                if st.button(
                    "SUBMIT ANSWER",
                    key="r3_submit2",
                    type="primary",
                    use_container_width=True
                ):

                    normalized_answer = (
                        answer.replace(" ", "")
                        .replace("**", "^")
                        .lower()
                    )

                    is_correct = normalized_answer in [
                        "1/(x+1)^2",
                        "1/(1+x)^2",
                        "1/(x+1)²"
                    ]

                    save_attempt(
                        "ROOM 3 - LIBRARY",
                        2,
                        "f(x) = x/(x + 1)",
                        answer,
                        "1/(x+1)^2",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:
                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:
                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:
                if st.button(
                    "USE HINT",
                    key="r3_hint2",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:
                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:
                        use_hint(
                            "Quotient Rule: (u/v)' = (u'v - uv') / v^2. "
                            "Let u = x and v = x + 1."
                        )

                    st.rerun()

    # CHALLENGE 3 - CHAIN RULE
    elif st.session_state.room3_object == "shelf3":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">SHELF 3 OF 3 — CHAIN RULE</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")
            st.latex(r"f(x) = (2x + 3)^4")

            answer = st.text_input(
                "YOUR ANSWER",
                key="r3_answer3"
            )

            left, right = st.columns(2)

            with left:
                if st.button(
                    "SUBMIT ANSWER",
                    key="r3_submit3",
                    type="primary",
                    use_container_width=True
                ):

                    normalized_answer = (
                        answer.replace(" ", "")
                        .replace("**", "^")
                        .lower()
                    )

                    is_correct = normalized_answer in [
                        "8(2x+3)^3",
                        "8(3+2x)^3"
                    ]

                    save_attempt(
                        "ROOM 3 - LIBRARY",
                        3,
                        "f(x) = (2x + 3)^4",
                        answer,
                        "8(2x+3)^3",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:
                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:
                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:
                if st.button(
                    "USE HINT",
                    key="r3_hint3",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:
                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:
                        use_hint(
                            "Chain Rule: differentiate the outer power first, "
                            "then multiply by the derivative of the inside "
                            "(2x + 3)."
                        )

                    st.rerun()

    # FEEDBACK
    if st.session_state.feedback == "correct":

        st.success("Correct! You completed the challenge.")

        if st.button(
            "CONTINUE",
            key="r3_continue",
            type="primary"
        ):

            current_shelf = st.session_state.room3_object

            # MARK CURRENT SHELF AS COMPLETED
            if current_shelf not in st.session_state.room3_completed:
                st.session_state.room3_completed.append(current_shelf)

            # CLEAR CHALLENGE FEEDBACK
            st.session_state.notification = ""
            st.session_state.notification_type = ""
            st.session_state.feedback = ""
            st.session_state.hint_message = ""
            st.session_state.hint_used_this_question = False

            # RETURN TO SHELF SELECTION
            st.session_state.room3_object = None

            # ALL THREE CHALLENGES COMPLETED
            if len(st.session_state.room3_completed) == 3:

                st.session_state.room3_cleared = True

                if "Gold Key" not in st.session_state.keys_collected:
                    st.session_state.keys_collected.append("Gold Key")

                st.session_state.notification = "🔑 GOLD KEY COLLECTED!"
                st.session_state.notification_type = "warning"

                # RETURN TO STORY PAGE
                st.session_state.page = "story"

            st.rerun()

    elif st.session_state.feedback == "wrong":

        st.error("Incorrect! One life and five seconds deducted.")

        st.session_state.feedback = ""

        if st.session_state.game_over:
            st.rerun()

    # HINT MESSAGE
    if st.session_state.hint_message:
        st.info(st.session_state.hint_message)

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    display_jumpscare()


def room4():

    design()

    # ==========================================
    # ROOM 4 INITIALIZATION
    # ==========================================

    if "room4_object" not in st.session_state:
        st.session_state.room4_object = None

    if "room4_completed" not in st.session_state:
        st.session_state.room4_completed = []

    if "room4_notice" not in st.session_state:
        st.session_state.room4_notice = ""

    if "room4_cleared" not in st.session_state:
        st.session_state.room4_cleared = False

    # ==========================================
    # ROOM 4 COMPLETION SCREEN
    # Only appears when revisiting a cleared room
    # ==========================================

    if st.session_state.room4_cleared:

        try:
            with open("crystal.png", "rb") as image_file:
                crystal = base64.b64encode(
                    image_file.read()
                ).decode("utf-8")

            crystal_image = (
                '<img src="data:image/png;base64,'
                + crystal +
                '" class="key-image">'
            )

        except FileNotFoundError:
            crystal_image = ""

        completion_html = """
        <style>

        @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&display=swap');

        .completed-room {
            background:
                radial-gradient(circle at top, #49351F 0%, #241A12 55%, #130E0A 100%);
            border: 3px double #D8B66A;
            border-radius: 18px;
            padding: 38px 20px;
            text-align: center;
            color: #F4E6C4;
            box-shadow: 0 0 25px rgba(218, 177, 87, 0.20);
            font-family: 'Cinzel', serif;
        }

        .completed-room .chapter {
            color: #D9B96E;
            font-size: 13px;
            letter-spacing: 5px;
            font-weight: 800;
        }

        .completed-room h1 {
            color: #F8E6B2;
            font-size: 34px;
            font-weight: 900;
            letter-spacing: 3px;
            margin: 12px 0;
        }

        .completed-room .room-name {
            color: #D9B96E;
            font-size: 16px;
            letter-spacing: 2px;
            margin-bottom: 25px;
        }

        .completed-room .key-image {
            width: 145px;
            height: 145px;
            object-fit: contain;
            margin: 12px auto;
            filter: drop-shadow(0 0 15px rgba(130, 210, 255, 0.45));
        }

        .completed-room .key-title {
            color: #A9E3FF;
            font-size: 22px;
            font-weight: 900;
            letter-spacing: 3px;
            margin-top: 10px;
        }

        .completed-room .description {
            color: #D8C9A7;
            font-size: 13px;
            margin: 15px 0;
        }

        .completed-room .progress {
            color: #E8D7AC;
            font-size: 13px;
            letter-spacing: 2px;
            margin-top: 25px;
        }

        </style>

        <div class="completed-room">

            <div class="chapter">FINAL CHAPTER</div>

            <h1>EXIT UNLOCKED</h1>

            <div class="room-name">
                THE EXIT DOOR — FINAL CHALLENGE
            </div>

            CRYSTAL_IMAGE

            <div class="key-title">
                CRYSTAL KEY ACQUIRED
            </div>

            <div class="description">
                You have successfully completed all three locks
                and uncovered the final path.
            </div>

            <div class="progress">
                3 / 3 CHALLENGES COMPLETED
            </div>

        </div>
        """

        completion_html = completion_html.replace(
            "CRYSTAL_IMAGE",
            crystal_image
        )

        st.html(completion_html)

        st.markdown("<br>", unsafe_allow_html=True)

        _, center, _ = st.columns([1, 2, 1])

        with center:

            if st.button(
                "RETURN TO STORY",
                key="room4_completed_return",
                use_container_width=True
            ):
                st.session_state.page = "story"
                st.rerun()

        st.stop()

    # ==========================================
    # ROOM DESIGN
    # ==========================================

    header(
        "ROOM 04",
        "THE EXIT DOOR",
        "The final challenge — Unlock your way out"
    )

    # ==========================================
    # GAME OVER
    # ==========================================

    if st.session_state.game_over:

        st.error("GAME OVER! You ran out of lives or time.")

        if st.button("RETURN TO MENU"):
            st.session_state.page = "home"
            st.rerun()

        return

    # ==========================================
    # GAME STATUS
    # ==========================================

    game_status()
    progress_bar()
    floating_notification()
    key_inventory()

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    # ==========================================
    # CHALLENGE SELECTION
    # ==========================================

    if st.session_state.room4_object is None:

        st.markdown(
            """
            <div style="
                text-align:center;
                padding:15px 5px 20px 5px;
            ">
                <h2 style="
                    font-family:Cinzel, serif;
                    color:#E5C77D;
                    letter-spacing:3px;
                ">
                    THE THREE LOCKS
                </h2>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <style>

            div[class*="st-key-room4_lock"] button {
                background: linear-gradient(
                    145deg,
                    #49351F,
                    #241A12
                );
                border: 2px solid #B99450;
                border-radius: 12px;
                color: #F5E4B8;
                min-height: 105px;
                font-family: Cinzel, serif;
                font-weight: 800;
                letter-spacing: 1px;
                transition: 0.2s ease;
            }

            div[class*="st-key-room4_lock"] button:hover {
                border-color: #FFE09A;
                background: linear-gradient(
                    145deg,
                    #70502A,
                    #342315
                );
                color: #FFFFFF;
                transform: translateY(-3px);
            }

            </style>
            """,
            unsafe_allow_html=True
        )

        col1, col2, col3 = st.columns(3)

        # LOCK 1
        with col1:

            if st.button(
                "🔐 LOCK I\n\nTRIGONOMETRIC",
                key="room4_lock1",
                use_container_width=True
            ):

                if "lock1" in st.session_state.room4_completed:

                    st.session_state.room4_notice = (
                        "✓ YOU HAVE ALREADY COMPLETED LOCK 1!"
                    )

                else:

                    st.session_state.room4_notice = ""
                    st.session_state.room4_object = "lock1"
                    st.rerun()

        # LOCK 2
        with col2:

            if st.button(
                "🔐 LOCK II\n\nEXPONENTIAL",
                key="room4_lock2",
                use_container_width=True
            ):

                if "lock2" in st.session_state.room4_completed:

                    st.session_state.room4_notice = (
                        "✓ YOU HAVE ALREADY COMPLETED LOCK 2!"
                    )

                elif "lock1" not in st.session_state.room4_completed:

                    st.session_state.room4_notice = (
                        "🔒 COMPLETE LOCK 1 FIRST!"
                    )

                else:

                    st.session_state.room4_notice = ""
                    st.session_state.room4_object = "lock2"
                    st.rerun()

        # LOCK 3
        with col3:

            if st.button(
                "🔐 LOCK III\n\nPRODUCT RULE",
                key="room4_lock3",
                use_container_width=True
            ):

                if "lock3" in st.session_state.room4_completed:

                    st.session_state.room4_notice = (
                        "✓ YOU HAVE ALREADY COMPLETED LOCK 3!"
                    )

                elif "lock2" not in st.session_state.room4_completed:

                    st.session_state.room4_notice = (
                        "🔒 COMPLETE LOCK 2 FIRST!"
                    )

                else:

                    st.session_state.room4_notice = ""
                    st.session_state.room4_object = "lock3"
                    st.rerun()

        if st.session_state.room4_notice:
            st.warning(st.session_state.room4_notice)

        # LOCK STATUS
        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            """
            <div style="
                background:rgba(40,29,18,0.7);
                border:1px solid #806333;
                border-radius:12px;
                padding:15px;
                text-align:center;
                color:#DCC99B;
                font-size:13px;
            ">
                COMPLETE ALL THREE LOCKS TO ESCAPE
            </div>
            """,
            unsafe_allow_html=True
        )

            # ==========================================
        # SECRET FILE — ROOM 4
        # ==========================================

        st.markdown(
            '<div class="gold-line"></div>',
            unsafe_allow_html=True
        )

        st.markdown("### 📁 FINAL CLASSIFIED DOCUMENT")

        st.caption(
            "A sealed report has been left beside the exit door. "
            "Its contents appear to concern the incident in Classroom 204."
        )

        if st.button(
            "🔍 DISCOVER FILE 004",
            key="discover_file_004",
            use_container_width=True
        ):
            st.session_state.current_secret_file = "file_004"
            st.session_state.page = "secret_file"
            st.rerun()

    # ==========================================
    # CHALLENGE 1 — TRIGONOMETRIC
    # ==========================================

    elif st.session_state.room4_object == "lock1":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">LOCK I — TRIGONOMETRIC FUNCTION WITH CHAIN RULE</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")

            st.latex(r"f(x) = \sin(2x)")

            answer = st.text_input(
                "YOUR ANSWER",
                key="r4_answer1"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    key="r4_submit1",
                    type="primary",
                    use_container_width=True
                ):

                    normalized = (
                        answer.lower()
                        .replace(" ", "")
                        .replace("**", "^")
                        .replace("*", "")
                    )

                    is_correct = normalized in [
                        "2cos(2x)",
                        "2cos2x"
                    ]

                    save_attempt(
                        "ROOM 4 - EXIT DOOR",
                        1,
                        "f(x) = sin(2x)",
                        answer,
                        "2cos(2x)",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:

                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:

                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    key="r4_hint1",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:

                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:

                        use_hint(
                            "Apply the Chain Rule: differentiate the outer sine function first, then multiply by the derivative of the inner function (2x)."
                        )

                    st.rerun()

    # ==========================================
    # CHALLENGE 2 — EXPONENTIAL
    # ==========================================

    elif st.session_state.room4_object == "lock2":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">LOCK II — EXPONENTIAL FUNCTIONS</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")

            st.latex(r"f(u) = 5^u")

            answer = st.text_input(
                "YOUR ANSWER (e.g. 3^x ln(3))",
                key="r4_answer2"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    key="r4_submit2",
                    type="primary",
                    use_container_width=True
                ):

                    normalized = (
                        answer.lower()
                        .replace(" ", "")
                        .replace("**", "^")
                        .replace("*", "")
                    )

                    is_correct = normalized in [
                        "5^uln(5)"
                    ]

                    save_attempt(
                        "ROOM 4 - EXIT DOOR",
                        2,
                        "f(u) = 5^u",
                        answer,
                        "5^u ln(5)",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:

                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:

                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    key="r4_hint2",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:

                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:

                        use_hint(
                            "Formula: d/du(a^u) = a^u ln(a)"
                        )

                    st.rerun()

    # ==========================================
    # CHALLENGE 3 — PRODUCT RULE
    # ==========================================

    elif st.session_state.room4_object == "lock3":

        with st.container(border=True):

            st.markdown(
                '<div class="section-title">LOCK III — PRODUCT RULE WITH EXPONENTIAL AND TRIGONOMETRIC FUNCTIONS</div>',
                unsafe_allow_html=True
            )

            st.write("Find the derivative of the function:")

            st.latex(r"f(x) = e^x \tan x")

            answer = st.text_input(
                "YOUR ANSWER",
                key="r4_answer3"
            )

            left, right = st.columns(2)

            with left:

                if st.button(
                    "SUBMIT ANSWER",
                    key="r4_submit3",
                    type="primary",
                    use_container_width=True
                ):

                    normalized = (
                        answer.lower()
                        .replace(" ", "")
                        .replace("**", "^")
                        .replace("*", "")
                    )

                    is_correct = normalized in [
                        "e^xtan(x)+e^xsec^2(x)",
                        "e^x(sec^2(x)+tan(x))",
                        "e^xtanx+e^xsec^2x",
                        "e^x(sec^2x+tanx)"
                    ]

                    save_attempt(
                        "ROOM 4 - EXIT DOOR",
                        3,
                        "f(x) = e^x tan x",
                        answer,
                        "e^x tan(x)+e^x sec^2(x)",
                        is_correct
                    )

                    trigger_jumpscare(is_correct)

                    if is_correct:

                        st.session_state.feedback = "correct"
                        st.session_state.notification = "✓ CORRECT ANSWER!"
                        st.session_state.notification_type = "success"

                    else:

                        wrong_answer()
                        st.session_state.feedback = "wrong"
                        st.session_state.notification = "✕ INCORRECT ANSWER!"
                        st.session_state.notification_type = "error"

                    st.rerun()

            with right:

                if st.button(
                    "USE HINT",
                    key="r4_hint3",
                    type="secondary",
                    use_container_width=True
                ):

                    if st.session_state.hint_used_this_question:

                        st.session_state.hint_message = (
                            "You can only use a hint once per challenge!"
                        )

                    else:

                        use_hint(
                            "Apply the Product Rule: (uv)' = u'v + uv'. Remember that the derivative of tan(x) is sec²(x)."
                        )

                    st.rerun()

    # ==========================================
    # FEEDBACK
    # ==========================================

    if st.session_state.feedback == "correct":

        st.success("Correct! You completed the lock.")

        if st.button(
            "CONTINUE",
            key="room4_continue",
            type="primary"
        ):

            completed_lock = st.session_state.room4_object

            if completed_lock not in st.session_state.room4_completed:
                st.session_state.room4_completed.append(completed_lock)

            st.session_state.notification = ""
            st.session_state.notification_type = ""

            st.session_state.feedback = ""
            st.session_state.hint_message = ""
            st.session_state.hint_used_this_question = False

            st.session_state.room4_object = None

            st.session_state.question_number = len(
                st.session_state.room4_completed
            )

            # ==================================
            # ALL THREE LOCKS COMPLETED
            # ==================================

            if len(st.session_state.room4_completed) == 3:

                st.session_state.room4_cleared = True
                st.session_state.end_time = time.time()

                if "Crystal Key" not in st.session_state.keys_collected:

                    st.session_state.keys_collected.append(
                        "Crystal Key"
                    )

                st.session_state.question_number = 0
                st.session_state.page = "ending"

            st.rerun()

    elif st.session_state.feedback == "wrong":

        st.error(
            "Incorrect! One life and five seconds deducted."
        )

        st.session_state.feedback = ""

        if st.session_state.game_over:
            st.rerun()

    # ==========================================
    # HINT MESSAGE
    # ==========================================

    if st.session_state.hint_message:

        st.info(st.session_state.hint_message)

    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    display_jumpscare()

# ==========================================
# ENDING PAGE
# ==========================================

def ending_page():

    design()

    st.write("")
    st.write("")

    # ENDING TITLE
    st.markdown("""
        <div class="section-title" style="text-align:center">
            THE FINAL MOMENT
        </div>

        <div class="main-title">
            YOU ESCAPED
        </div>

        <div class="subtitle">
            The Locked Classroom
        </div>

        <div class="gold-line"></div>
    """, unsafe_allow_html=True)

    st.write("")

    # ENDING STORY
    left, center, right = st.columns([1, 5, 1])

    with center:
        with st.container(border=True):

            st.markdown("""
                <div class="section-title" style="text-align:center">
                    ✦ THE EXIT IS OPEN ✦
                </div>
            """, unsafe_allow_html=True)

            st.write("")

            st.markdown("""
                <div class="story-text" style="text-align:center">
                    The classroom doors slowly swing open.
                    <br><br>
                    After solving every challenge and collecting
                    all four keys, you have finally found your way out.
                    <br><br>
                    The silence is broken.
                    The test is over.
                    <br><br>
                    <em>You have successfully escaped the classroom.</em>
                </div>
            """, unsafe_allow_html=True)

            st.write("")

            st.markdown("""
                <div class="subtitle" style="text-align:center">
                    4 ROOMS CLEARED • 12 CHALLENGES SOLVED
                </div>
            """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    # CONGRATULATIONS MESSAGE
    st.markdown("""
        <div class="section-title" style="text-align:center">
            CONGRATULATIONS, ESCAPE COMPLETE!
        </div>
    """, unsafe_allow_html=True)

    st.write("")

    # ACHIEVEMENTS AND REVIEW ANSWERS BUTTONS
    left, achievements, review, right = st.columns(
        [1, 2.5, 2.5, 1]
    )

    with achievements:
        if st.button(
            "🏆 SEE ACHIEVEMENTS",
            type="primary",
            use_container_width=True
        ):
            st.session_state.page = "achievements"
            st.rerun()

    with review:
        if st.button(
            "📖 REVIEW ANSWERS",
            type="primary",
            use_container_width=True
        ):
            st.session_state.page = "review"
            st.rerun()

    st.write("")
    st.write("")

    # ENDING BUTTONS
    left, again, gap, menu, right = st.columns(
        [1, 2.5, 0.3, 2.5, 1]
    )

    with again:
        if st.button(
            "PLAY AGAIN",
            type="secondary",
            use_container_width=True
        ):
            reset_game()
            st.session_state.page = "story"
            st.rerun()

    with menu:
        if st.button(
            "MAIN MENU",
            type="secondary",
            use_container_width=True
        ):
            reset_game()
            st.session_state.page = "home"
            st.rerun()

# ==========================================
# ACHIEVEMENTS PAGE
# ==========================================

def achievements_page():

    design()

    st.write("")
    st.write("")

    # PAGE TITLE
    st.markdown("""
        <div class="section-title" style="text-align:center">
            YOUR FINAL REWARDS
        </div>

        <div class="main-title">
            ACHIEVEMENTS
        </div>

        <div class="subtitle">
            The Locked Classroom
        </div>

        <div class="gold-line"></div>
    """, unsafe_allow_html=True)

    st.write("")

    # ACHIEVEMENT DATA
    achievements = [
        {
            "name": "KEY COLLECTOR",
            "icon": "🔑",
            "description": "Collect all four keys.",
            "unlocked": len(st.session_state.keys_collected) == 4
        },
        {
            "name": "UNTOUCHABLE",
            "icon": "❤️",
            "description": "Finish the game with all three lives.",
            "unlocked": st.session_state.lives == 3
        },
        {
            "name": "INDEPENDENT THINKER",
            "icon": "💡",
            "description": "Complete the game without using hints.",
            "unlocked": st.session_state.hints_used == 0
        },
        {
            "name": "PERFECT RUN",
            "icon": "🎯",
            "description": "Complete the game without incorrect answers.",
            "unlocked": st.session_state.wrong_answers == 0
        },
        {
            "name": "ESCAPE MASTER",
            "icon": "🎓",
            "description": "Complete all twelve challenges.",
            "unlocked": (
                st.session_state.room1_cleared
                and st.session_state.room2_cleared
                and st.session_state.room3_cleared
                and st.session_state.room4_cleared
            )
        }
    ]

    # UNLOCKED COUNT
    unlocked_count = sum(
        achievement["unlocked"]
        for achievement in achievements
    )

    st.markdown(f"""
        <div style="
            text-align:center;
            font-size:20px;
            font-weight:bold;
            margin:15px 0 25px 0;
            color:#D4AF37;
        ">
            {unlocked_count} / {len(achievements)} ACHIEVEMENTS UNLOCKED
        </div>
    """, unsafe_allow_html=True)

    # ACHIEVEMENT CARDS
    for i in range(0, len(achievements), 2):

        col1, col2 = st.columns(2)

        for col, achievement in zip(
            [col1, col2],
            achievements[i:i + 2]
        ):

            with col:

                if achievement["unlocked"]:
                    status = "✓ UNLOCKED"
                    border_color = "#D4AF37"
                    opacity = "1"
                else:
                    status = "🔒 LOCKED"
                    border_color = "#555555"
                    opacity = "0.55"

                card_html = f"""
                    <div style="
                        border:1px solid {border_color};
                        border-radius:12px;
                        padding:25px 15px;
                        margin-bottom:18px;
                        text-align:center;
                        background:rgba(0,0,0,0.55);
                        opacity:{opacity};
                        min-height:190px;
                        font-family:Arial, sans-serif;
                    ">
                        <div style="
                            font-size:42px;
                            margin-bottom:10px;
                        ">
                            {achievement["icon"]}
                        </div>

                        <div style="
                            font-size:19px;
                            font-weight:bold;
                            color:#D4AF37;
                            margin-bottom:10px;
                        ">
                            {achievement["name"]}
                        </div>

                        <div style="
                            font-size:14px;
                            color:#FFFFFF;
                            margin-bottom:15px;
                        ">
                            {achievement["description"]}
                        </div>

                        <div style="
                            font-size:12px;
                            font-weight:bold;
                            color:{border_color};
                        ">
                            {status}
                        </div>
                    </div>
                """

                st.html(card_html)

    st.write("")
    st.markdown(
        '<div class="gold-line"></div>',
        unsafe_allow_html=True
    )

    # BACK TO ENDING BUTTON
    left, center, right = st.columns([1, 2, 1])

    with center:
        if st.button(
            "← BACK TO ENDING",
            use_container_width=True
        ):
            st.session_state.page = "ending"
            st.rerun()


def review_answers():

    design()

    header(
        "REVIEW",
        "ANSWER HISTORY",
        "Review your submitted answers"
    )

    st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    rooms = [
        {
            "name": "ROOM 1 - BLACKBOARD",
            "questions": [
                r"\lim_{x\to2}(3x+4)",
                r"\lim_{x\to2}\frac{x^2-4}{x-2}",
                r"\lim_{x\to1}\frac{x^2+3x-4}{x-1}"
            ]
        },
        {
            "name": "ROOM 2 - TEACHER'S DESK",
            "questions": [
                r"f(x)=4x^3",
                r"f(x)=5x^2-3x+7",
                r"f(x)=10x^4+9x^3+4x^2+x+67"
            ]
        },
        {
            "name": "ROOM 3 - LIBRARY",
            "questions": [
                r"f(x)=x^2(3x+1)",
                r"f(x)=\frac{x}{x+1}",
                r"f(x)=(2x+3)^4"
            ]
        },
        {
            "name": "ROOM 4 - EXIT DOOR",
            "questions": [
                r"f(x)=\sin(2x)",
                r"f(u)=5^u",
                r"f(x)=e^x\tan(x)"
            ]
        }
    ]

    for room_index, room in enumerate(rooms):

        st.markdown(f"### {room['name']}")

        for challenge_index, question in enumerate(room["questions"], start=1):

            attempts = [
                item for item in st.session_state.answer_history
                if item["room"] == room["name"]
                and item["challenge"] == challenge_index
            ]

            with st.expander(f"CHALLENGE {challenge_index}"):

                st.write("**Question:**")
                st.latex(question)

                if not attempts:

                    st.warning("Not Attempted")

                else:

                    for attempt_number, attempt in enumerate(attempts, start=1):

                        st.markdown(f"**Attempt {attempt_number}**")

                        st.write(f"Your Answer: {attempt['your_answer']}")

                        if attempt["is_correct"]:

                            st.success("Correct!")

                        else:

                            st.error("Incorrect!")
                            st.write(
                                f"Correct Answer: {attempt['correct_answer']}"
                            )

                        st.markdown("---")

        st.markdown('<div class="gold-line"></div>', unsafe_allow_html=True)

    if st.button("BACK TO ENDING", type="primary", use_container_width=True):

        st.session_state.page = "ending"
        st.rerun()

# ==========================================
# SECRET FILE DOCUMENT VIEWER
# ==========================================

def display_secret_file():

    design()

    file_id = st.session_state.current_secret_file

    # CHECK IF A FILE IS SELECTED
    if file_id not in SECRET_FILE_DATA:
        st.warning("No secret file selected.")
        return

    file_data = SECRET_FILE_DATA[file_id]

    # DOCUMENT HEADER
    header(
        "THE LOCKED CLASSROOM",
        "CONFIDENTIAL RECORD",
        "Unauthorized access is strictly prohibited."
    )

    st.write("")

    
    # DOCUMENT DESIGN

    document_html = f"""
<div style="
    background: linear-gradient(135deg, #e8dfc8, #d4c6a5);
    color: #302719;
    padding: 35px;
    border: 5px double #6b5738;
    border-radius: 4px;
    box-shadow: 0 8px 25px rgba(0,0,0,0.5);
">

    <div style="
        text-align: center;
        font-family: Georgia;
        letter-spacing: 4px;
        font-size: 13px;
        color: #713d32;
        font-weight: bold;
    ">
        CONFIDENTIAL — RESTRICTED ACCESS
    </div>

    <hr style="border: 1px solid #8b7857;">

    <div style="
        text-align: center;
        font-family: Georgia;
        font-size: 30px;
        font-weight: bold;
        letter-spacing: 2px;
    ">
        {file_data["number"]}
    </div>

    <div style="
        text-align: center;
        font-family: Georgia;
        font-size: 22px;
        margin-top: 10px;
    ">
        {file_data["title"]}
    </div>

    <hr style="border: 1px solid #8b7857;">

    <div style="
        font-family: Georgia;
        font-size: 15px;
        line-height: 1.8;
    ">
        <b>DATE:</b> {file_data["date"]}<br>
        <b>LOCATION:</b> {file_data["location"]}
    </div>

    <hr style="border: 1px solid #8b7857;">

    <div style="
        font-family: Georgia;
        font-size: 17px;
        line-height: 1.9;
        white-space: pre-line;
        text-align: justify;
    ">
        {file_data["content"]}
    </div>

    <hr style="border: 1px solid #8b7857;">

    <div style="
        text-align: center;
        color: #713d32;
        font-size: 12px;
        letter-spacing: 3px;
        font-weight: bold;
    ">
        END OF DOCUMENT
    </div>

</div>
"""

    components.html(
    document_html,
    height=750,
    scrolling=True
)


    st.write("")

    # COLLECTION STATUS
    if file_id in st.session_state.secret_files:

        st.success("FILE ALREADY COLLECTED")

    else:

        if st.button(
            "COLLECT FILE",
            type="primary",
            use_container_width=True,
            key="collect_" + file_id
        ):

            st.session_state.secret_files.append(file_id)

            st.session_state.notification = "SECRET FILE COLLECTED!"
            st.session_state.notification_type = "success"

            st.rerun()

    st.write("")

    # CLOSE DOCUMENT
    if st.button(
        "CLOSE DOCUMENT",
        use_container_width=True,
        key="close_" + file_id
    ):

        return_pages = {
            "file_001": "room1",
            "file_002": "room2",
            "file_003": "room3",
            "file_004": "room4"
        }

        st.session_state.page = return_pages[file_id]
        st.session_state.current_secret_file = None

        st.rerun()

# ==========================================
# PAGE NAVIGATION
# ==========================================
presenter_mode()

if st.session_state.page == "home":
    home_page()

elif st.session_state.page == "story":
    story_page()

elif st.session_state.page == "instructions":
    instructions_page()

elif st.session_state.page == "room1":
    room1()

elif st.session_state.page == "room2":
    room2()
    
elif st.session_state.page == "room3":
    room3()
    
elif st.session_state.page == "room4":
    room4()
    
elif st.session_state.page == "ending":
    ending_page()
    
elif st.session_state.page == "achievements":
    achievements_page()
    
elif st.session_state.page == "review":
    review_answers()

elif st.session_state.page == "secret_file":
    display_secret_file()
