import streamlit as st
from streamlit_mic_recorder import mic_recorder
from services.sarvam_service import transcribe_audio
from services.groq_service import extract_case_sheet

st.title("HomeoNetix Voice Rx")

audio = mic_recorder(
    start_prompt="🎤 Start Recording",
    stop_prompt="⏹ Stop Recording"
)

if audio:
    st.audio(audio["bytes"])

    if st.button("Process Voice"):
        file_path = "uploads/temp.wav"

        # Save audio file
        with open(file_path, "wb") as f:
            f.write(audio["bytes"])

        st.info("Transcribing...")

        # STEP 1: Speech to text
        transcript_result = transcribe_audio(file_path)

        # SAFE HANDLING (important because SDK may return object or string)
        if hasattr(transcript_result, "transcript"):
            transcript_text = transcript_result.transcript
        else:
            transcript_text = transcript_result

        st.subheader("Transcript")
        st.write(transcript_text)

        st.info("Extracting case sheet...")

        # STEP 2: Groq extraction
        result = extract_case_sheet(transcript_text)

        st.subheader("Structured Output")

        try:
            st.json(result)
        except:
            st.write(result)