import streamlit as st
import tempfile
import subprocess

def synthesize_speech(text):
    combined_text = "\n".join([line.strip() for line in text.splitlines() if line.strip()])
    temp_fp = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
    # Pass text via stdin to espeak
    subprocess.run(
        ["espeak", "-w", temp_fp.name],
        input=combined_text,
        text=True
    )
    return temp_fp.name

st.set_page_config(page_title="Text to Speech", page_icon="🗣️")
st.title("🗣️ Text to Speech App")
st.write("Enter text and hear it spoken aloud.")

text_input = st.text_area("Enter text here:")

if st.button("Convert to Speech"):
    if not text_input.strip():
        st.warning("Please enter some text.")
    else:
        audio_file = synthesize_speech(text_input)
        st.success("Speech synthesized successfully!")
        st.audio(audio_file, format='audio/wav')
        # Optionally delete file after playback
        # os.remove(audio_file)
