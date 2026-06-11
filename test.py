from services.sarvam_service import transcribe_audio

transcript = transcribe_audio("sample.wav")

print(transcript)