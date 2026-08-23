import streamlit as st
import speech_recognition as sr

st.title("🎙️ Speech-to-Text Transcription")

st.write("Upload a WAV audio file and convert speech into text.")

audio_file = st.file_uploader(
    "Upload your audio file",
    type=["wav"]
)

if audio_file is not None:

    st.success("✅ Audio file uploaded successfully!")

    st.audio(audio_file)

    st.write("File name:", audio_file.name)
    st.write("File size:", audio_file.size, "bytes")

    if st.button("Convert to Text"):

        st.info("⏳ Processing audio...")

        recognizer = sr.Recognizer()

        try:
            # Save uploaded audio
            with open("temp.wav", "wb") as file:
                file.write(audio_file.getbuffer())

            st.write("✅ Audio file saved")

            # Read audio
            with sr.AudioFile("temp.wav") as source:

                st.write("🎧 Reading audio...")
                audio_data = recognizer.record(source)

            st.write("🤖 Sending audio for speech recognition...")

            # Speech to text
            text = recognizer.recognize_google(audio_data)

            st.success("✅ Speech recognized successfully!")

            st.subheader("📝 Transcribed Text")

            if text:
                st.write(text)
            else:
                st.warning("⚠️ No text was detected.")

        except sr.UnknownValueError:

            st.error(
                "❌ Google Speech Recognition could not understand the audio."
            )

        except sr.RequestError as e:

            st.error(
                f"❌ Could not connect to Google Speech Recognition: {e}"
            )

        except Exception as e:

            st.error(f"❌ Error occurred: {e}")