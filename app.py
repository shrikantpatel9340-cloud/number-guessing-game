import streamlit as st
import random

# Page configuration
st.set_page_config(
    page_title="Number Guessing Game",
    page_icon="🎮"
)

# Game heading
st.title("🎮 Number Guessing Game")
st.write("I have selected a number between 1 and 100.")
st.write("Can you guess the correct number?")

# Initialize game
if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.message = ""

# User input
guess = st.number_input(
    "Enter your guess:",
    min_value=1,
    max_value=100,
    step=1
)

# Submit button
if st.button("Submit Guess"):

    if not st.session_state.game_over:

        st.session_state.attempts += 1

        if guess < st.session_state.secret_number:
            st.session_state.message = "Too low! Try higher."

        elif guess > st.session_state.secret_number:
            st.session_state.message = "Too high! Try lower."

        else:
            st.session_state.message = "🎉 Congratulations! You won!"
            st.session_state.game_over = True

        if (
            st.session_state.attempts >= 7
            and not st.session_state.game_over
        ):
            st.session_state.message = (
                "Game Over! The correct number was "
                + str(st.session_state.secret_number)
            )
            st.session_state.game_over = True

# Display result
if st.session_state.message:
    st.info(st.session_state.message)

# Attempts remaining
st.write(
    "Attempts remaining:",
    7 - st.session_state.attempts
)

# Play again
if st.button("🔄 Play Again"):
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.message = ""
    st.rerun()