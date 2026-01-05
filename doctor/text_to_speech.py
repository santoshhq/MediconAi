from gtts import gTTS
import subprocess , platform
def text_to_speech(input_text):  
    audio_text=gTTS(
        text=input_text,
        lang='en',
        
    )
    audio_text.save("gtts_output.mp3")
    subprocess.run([
    "ffmpeg", "-y",
    "-i", "gtts_output.mp3",
    "gtts_output.wav"
], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    os_name=platform.system()
    try:
        if os_name=='Windows':
             subprocess.run(
                    ["powershell", "-c",
                     f'(New-Object Media.SoundPlayer "gtts_output.wav").PlaySync();'],
                    check=True
                )
        elif os_name=='Darwin':
            subprocess.run(['afplay', "gtts_output.wav"])
        elif os_name=='Linux':
            subprocess.run(['aplay', "gtts_output.wav"])
        else:
            print(f"Unsupported OS: {os_name}. Cannot play audio automatically.") 
    except Exception as e:
        print(f"Error playing audio: {e}")
                   
#text="HI this is test message from gtts"
#text_to_speech(input_text=text)    