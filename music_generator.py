import streamlit as st
import numpy as np
import soundfile as sf

st.title("🎵 AI Music Generator")
st.write("Click the button to generate AI music")

def generate_music():
    sample_rate = 44100
    duration = 10  # seconds

    t = np.linspace(0, duration, int(sample_rate * duration))
    
    # Simple AI-generated melody using sine waves
    frequencies = [261.63, 293.66, 329.63, 349.23, 392.00]  # C D E F G
    music = np.sin(2 * np.pi * np.random.choice(frequencies) * t)

    sf.write("generated_music.wav", music, sample_rate)

if st.button("Generate Music"):
    generate_music()
    st.success("Music generated successfully!")
    st.audio("generated_music.wav")
