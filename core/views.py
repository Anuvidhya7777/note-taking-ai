from django.shortcuts import render
import os
# Import the audio processing function from audio_processor.py
from core.utils.audio_processor import process_audio

# Make sure the media folder exists
if not os.path.exists('media'):
    os.makedirs('media')

def upload_page(request):
    if request.method == "POST" and request.FILES.get('audio_file'):
        audio_file = request.FILES['audio_file']

        # Save the uploaded file temporarily
        audio_path = os.path.join('media', audio_file.name)

        # Write the uploaded file to the specified path
        with open(audio_path, 'wb') as f:
            for chunk in audio_file.chunks():
                f.write(chunk)

        print(f"File uploaded to: {audio_path}")  # ✅ Now inside the POST block

        # Process the audio file (transcription and summary)
        transcript, summary = process_audio(audio_path)

        print("Transcript:", transcript)
        print("Summary:", summary)

        return render(request, 'core/summary.html', {
            'transcript': transcript,
            'summary': summary
        })

    # This will render the upload page for GET requests
    return render(request, 'core/upload.html')

def summary_page(request):
    return render(request, 'core/summary.html')

