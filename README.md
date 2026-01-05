# AI Medical Assistant

An AI-powered medical assistant that combines speech recognition, computer vision, and natural language processing to provide medical insights. The system accepts voice input and medical images, then provides spoken responses using advanced AI models.

## Features

- 🎙️ **Voice Input**: Record medical queries using your microphone
- 🖼️ **Image Analysis**: Upload and analyze medical images (X-rays, scans, etc.)
- 🤖 **AI-Powered Responses**: Powered by Google's Gemini 2.5 Flash model
- 🔊 **Text-to-Speech**: AI responses are converted to natural speech output
- 🖥️ **User-Friendly Interface**: Built with Gradio for easy interaction

## Technology Stack

- **Speech Recognition**: Groq's Whisper Large V3 model
- **AI Model**: Google Gemini 2.5 Flash (LangChain integration)
- **Text-to-Speech**: Google Text-to-Speech (gTTS)
- **Audio Processing**: FFmpeg, pydub, SpeechRecognition
- **UI Framework**: Gradio
- **Additional Tools**: LangChain, faster-whisper

## Project Structure

```
speechmodel/
├── app.py                      # Basic Whisper model implementation
├── doctor/
│   ├── finalui.py             # Main Gradio UI application
│   ├── real.py                # LLM brain and image encoding logic
│   ├── stt.py                 # Speech-to-text functionality
│   └── text_to_speech.py      # Text-to-speech conversion
└── README.md
```

## Prerequisites

- Python 3.8 or higher
- FFmpeg installed on your system
- API Keys:
  - Groq API Key (for speech transcription)
  - Google API Key (for Gemini model)

### Installing FFmpeg

**Windows:**
```bash
# Using Chocolatey
choco install ffmpeg

# Or download from: https://ffmpeg.org/download.html
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt-get install ffmpeg
```

## Installation

1. **Clone the repository**
```bash
cd speechmodel
```

2. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install required packages**
```bash
pip install faster-whisper
pip install gradio
pip install langchain-huggingface
pip install langchain-google-genai
pip install langchain-core
pip install python-dotenv
pip install gtts
pip install pydub
pip install SpeechRecognition
pip install groq
pip install pyaudio  # Required for microphone input
```

4. **Set up environment variables**

Create a `.env` file in the root directory:
```env
Groq_API_Key=your_groq_api_key_here
GOOGLE_API_KEY=your_google_api_key_here
```

## Usage

### Running the Main Application

```bash
python doctor/finalui.py
```

This will launch a Gradio interface in your web browser where you can:
1. Click the microphone button to record your medical query
2. Upload a medical image (optional)
3. Receive AI-generated medical insights
4. Listen to the spoken response

### Running the Basic Transcription Test

```bash
python app.py
```

This runs a basic audio transcription using the faster-whisper model.

## How It Works

1. **Voice Recording**: User records a medical question via microphone
2. **Speech-to-Text**: Audio is transcribed using Groq's Whisper model
3. **Image Processing**: Medical images are encoded to base64 format
4. **AI Analysis**: Query and image are sent to Google Gemini model
5. **Response Generation**: AI generates a medical insight (limited to 50 words)
6. **Text-to-Speech**: Response is converted to speech using gTTS
7. **Audio Playback**: Response is played back to the user

## Configuration

### Model Settings

- **Whisper Model**: `whisper-large-v3` (via Groq API)
- **LLM Model**: `gemini-2.5-flash`
- **Temperature**: 0.7 (for balanced creativity/consistency)
- **Response Limit**: 50 words (configurable in [real.py](doctor/real.py#L34))

### Audio Settings

- **Recording Timeout**: 20 seconds
- **Audio Format**: MP3 (128kbps)
- **TTS Language**: English

## Platform Support

The application supports cross-platform audio playback:
- **Windows**: PowerShell Media.SoundPlayer
- **macOS**: afplay
- **Linux**: aplay

## Important Notes

⚠️ **Disclaimer**: This AI assistant is for informational purposes only and should not be used as a substitute for professional medical advice, diagnosis, or treatment. Always consult with qualified healthcare professionals for medical concerns.

## Limitations

- Responses are limited to 50 words for conciseness
- Requires active internet connection for API calls
- Audio quality depends on microphone input
- Image analysis accuracy depends on image quality and format

## Troubleshooting

### Common Issues

**Microphone not working:**
- Ensure PyAudio is properly installed
- Check system microphone permissions
- Test with `python doctor/stt.py`

**FFmpeg not found:**
- Verify FFmpeg is installed: `ffmpeg -version`
- Add FFmpeg to system PATH

**API errors:**
- Verify API keys in `.env` file
- Check API rate limits and quotas
- Ensure internet connectivity

## Future Enhancements

- [ ] Support for multiple languages
- [ ] Medical history tracking
- [ ] Integration with medical databases
- [ ] Improved image analysis for specific conditions
- [ ] Export consultation reports

## License

This project is provided as-is for educational and research purposes.

## Contributing

Contributions, issues, and feature requests are welcome!

## Support

For issues or questions, please open an issue in the repository.

---

**Built with ❤️ using LangChain, Google Gemini, and Gradio**
