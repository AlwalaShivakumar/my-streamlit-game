import streamlit as st
import time # To simulate delays
import random # For random outcomes

# --- Game Configuration ---
GAME_TITLE = "Breaking Bad: Hank's Pursuit"
HANK_NAME = "Hank Schrader"
HEISENBERG_NAME = "Heisenberg" # For clarity in text
STARTING_DISTANCE = 100 # Distance Hank is behind Heisenberg
OBSTACLE_CHANCE = 0.4 # 40% chance of an obstacle each round
HEISENBERG_SPEED_MIN = 5
HEISENBERG_SPEED_MAX = 15
HANK_SPEED_MIN = 10
HANK_SPEED_MAX = 20

# --- Helper Functions ---
def display_image(caption=""):
    """Displays a placeholder for an image to be generated."""
    st.image("https://via.placeholder.com/600x300.png?text=Image+Generating...", caption=caption, use_column_width=True)

def initialize_game_state():
    """Sets up the initial game variables."""
    st.session_state['game_active'] = True
    st.session_state['distance'] = STARTING_DISTANCE
    st.session_state['score'] = 0
    st.session_state['messages'] = []
    st.session_state['game_over_reason'] = ""

def end_game(reason):
    st.session_state['game_active'] = False
    st.session_state['game_over_reason'] = reason
    st.session_state['messages'].append(f"**GAME OVER!** {reason}")

# --- Streamlit App Layout ---
st.set_page_config(
    page_title=GAME_TITLE,
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title(GAME_TITLE)
st.subheader(f"Help {HANK_NAME} catch {HEISENBERG_NAME}!")

# Initialize game state if not already present
if 'game_active' not in st.session_state:
    initialize_game_state()

# Sidebar for game status
with st.sidebar:
    st.header("Game Status")
    st.write(f"**Distance to {HEISENBERG_NAME}:** {st.session_state['distance']} meters")
    st.write(f"**Score (Moves Made):** {st.session_state['score']}")
    st.markdown("---")
    if st.session_state['game_active']:
        st.info("The chase is on!")
    else:
        st.error("Game Ended.")
    st.markdown("---")
    if st.button("Restart Game", key="restart_button"):
        initialize_game_state()
        st.session_state['messages'].append("Game restarted!")
        st.experimental_rerun() # Rerun to clear main content and start fresh

# Main Game Area
st.markdown("---")
st.empty().write("### The Pursuit") # Placeholder for the "Pursuit" section

# Display game messages
for msg in st.session_state['messages']:
    st.markdown(msg)

# Game Logic
if st.session_state['game_active']:
    st.session_state['score'] += 1
    current_distance = st.session_state['distance']

    # Heisenberg's move
    heisenberg_move = random.randint(HEISENBERG_SPEED_MIN, HEISENBERG_SPEED_MAX)
    current_distance += heisenberg_move # Heisenberg gets further away

    # Hank's choices
    st.subheader(f"Round {st.session_state['score']}")

    # --- Generate a background image based on current scenario ---
    if current_distance <= 20:
        st.info("Heisenberg is just ahead! Close in!")
        # Image: Hank close to Heisenberg in a tense environment
        st.caption("Hank closing in on Heisenberg in a tense urban environment")
        st.write("Description for image: A high-angle, dynamic shot showing Hank Schrader in pursuit, just meters behind an obscured figure resembling Walter White/Heisenberg, through a grimy, industrial alleyway at dusk. There are faint hints of a blue chemical glow in the background. The scene is tense and fast-paced. Realistic, cinematic style.")
        
    elif current_distance < 60:
        st.info(f"{HANK_NAME} is gaining ground!")
        # Image: Hank in a pursuit, moderately close
        st.caption("Hank in active pursuit, moderately close to Heisenberg")
        st.write("Description for image: Hank Schrader, determined expression, mid-stride, running through a suburban street. In the distance, a figure resembling Walter White/Heisenberg is visible, turning a corner. Daylight, realistic style.")
        
    else:
        st.warning(f"{HEISENBERG_NAME} is still quite a distance away.")
        # Image: Hank starting the chase
        st.caption("Hank beginning the chase, Heisenberg in the distance")
        st.write("Description for image: Hank Schrader, wearing a DEA jacket, surveying a wide-open desert landscape with a determined look. In the far distance, a barely visible, dark figure (Heisenberg) is speeding away in a classic American car. Early morning light, realistic, wide shot.")
        

    st.markdown("What is " + HANK_NAME + "'s next move?")
    choice = st.radio(
        "Choose an action:",
        ["Sprint (High Risk/High Reward)", "Maintain Pace (Moderate Risk/Moderate Reward)", "Investigate Shortcut (Low Risk/Variable Reward)"]
    )

    hank_move = 0
    message = ""
    outcome_image = None
    image_description = ""

    if choice == "Sprint (High Risk/High Reward)":
        hank_move = random.randint(HANK_SPEED_MIN + 5, HANK_SPEED_MAX + 10) # Faster
        current_distance -= hank_move
        message += f"🏃 {HANK_NAME} unleashed a powerful sprint, covering {hank_move} meters!"
        image_description = "Hank Schrader sprinting intensely through an urban landscape, sweat on his brow, focused on a distant target. Dynamic, motion blur, realistic."
        
        # High chance of obstacle
        if random.random() < OBSTACLE_CHANCE * 1.5:
            obstacle_impact = random.randint(5, 20)
            current_distance += obstacle_impact # Lost ground due to obstacle
            message += f" Oh no! {HANK_NAME} hit an unexpected obstacle and lost {obstacle_impact} meters!"
            image_description = "Hank Schrader tripping over a discarded meth lab barrel in a dark alley, looking surprised and frustrated, but quickly recovering. Dynamic, realistic."
            
    elif choice == "Maintain Pace (Moderate Risk/Moderate Reward)":
        hank_move = random.randint(HANK_SPEED_MIN, HANK_SPEED_MAX) # Normal speed
        current_distance -= hank_move
        message += f"🚶 {HANK_NAME} maintained a steady pace, covering {hank_move} meters."
        image_description = "Hank Schrader jogging steadily through a suburban neighborhood, looking alert but composed, scanning his surroundings. Realistic, calm but purposeful."
        
        # Moderate chance of obstacle
        if random.random() < OBSTACLE_CHANCE:
            obstacle_impact = random.randint(2, 10)
            current_distance += obstacle_impact
            message += f" Watch out! {HANK_NAME} navigated around a small obstacle, losing {obstacle_impact} meters but avoiding a major fall."
            image_description = "Hank Schrader deftly sidestepping a fallen street sign in a busy street, showing agility. Realistic, subtle motion blur."
            
    elif choice == "Investigate Shortcut (Low Risk/Variable Reward)":
        hank_move = random.randint(HANK_SPEED_MIN - 5, HANK_SPEED_MAX + 5) # Slower but potentially gain
        if random.random() < 0.6: # 60% chance of good shortcut
            shortcut_gain = random.randint(5, 25)
            current_distance -= hank_move + shortcut_gain
            message += f"➡️ {HANK_NAME} found a clever shortcut, gaining an extra {shortcut_gain} meters! Total {hank_move + shortcut_gain} meters covered."
            image_description = "Hank Schrader discovering a narrow, untraveled dirt path behind a building, looking surprised and hopeful. Sunlight filtering through trees, realistic."
            
        else: # 40% chance of bad shortcut
            shortcut_loss = random.randint(5, 15)
            current_distance += shortcut_loss
            message += f"❌ The shortcut was a dead end! {HANK_NAME} lost {shortcut_loss} meters and covered only {hank_move} meters."
            image_description = "Hank Schrader standing frustrated in front of a chain-link fence blocking a supposed shortcut, shaking his head. Urban decay, graffiti, realistic."
            

    # Update distance after Hank's move
    st.session_state['distance'] = max(0, current_distance) # Distance cannot be negative

    st.session_state['messages'].append(message)

    # --- Display outcome image ---
    if image_description:
        st.write("Description for image: " + image_description)
        

    # Check for game end conditions
    if st.session_state['distance'] <= 0:
        end_game(f"{HANK_NAME} has caught {HEISENBERG_NAME}! Justice is served!")
        st.balloons()
        
    elif st.session_state['score'] >= 15: # Max rounds
        end_game(f"{HEISENBERG_NAME} escaped after too many rounds! {HANK_NAME} lost his lead.")
        

    # Display current status after round
    if st.session_state['game_active']:
        st.markdown(f"**Current Distance to {HEISENBERG_NAME}:** {st.session_state['distance']} meters")
        st.markdown(f"**Score (Moves Made):** {st.session_state['score']}")

else: # Game is not active
    st.error(f"### {st.session_state['game_over_reason']}")
    if "caught" in st.session_state['game_over_reason'].lower():
        st.write("Description for image: Hank Schrader triumphantly apprehending Walter White/Heisenberg in a dramatic, close-up shot. Walter White looks defeated. Realistic, intense moment of capture.")
        
    elif "escaped" in st.session_state['game_over_reason'].lower():
        st.write("Description for image: A silhouette of Walter White/Heisenberg driving away in a distant car, leaving a frustrated Hank Schrader in the foreground, defeated, hands on his hips. Sunset, wide shot, realistic.")
        
    st.info("Click 'Restart Game' in the sidebar to play again!")

# Clear old messages to keep the display clean on rerun
if len(st.session_state['messages']) > 5: # Keep last 5 messages
    st.session_state['messages'] = st.session_state['messages'][-5:]