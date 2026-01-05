from real import brain_llm, encode_image_to_base64
from stt import stt_model, record_audio
from text_to_speech import text_to_speech

import gradio as gr
import os



def process_input(speech_file,imagepath):
    speech_to_text=stt_model(record_audio(speech_file))
    ai_response=brain_llm(speech_to_text,imagepath)
    txtto_speech=text_to_speech(ai_response.content)
    return ai_response.content, txtto_speech, "temp.mp3"


iface=gr.Interface(
    fn=process_input,
    inputs=[
        gr.Audio(sources="microphone", type="filepath", label="Record your speech"),
        gr.Image(type="filepath", label="Upload Medical Image")
        ],
    outputs=[
        gr.Textbox(label="AI Doctor Response", lines=5),
        gr.Audio(label="Response Audio", ),
        gr.Audio("temp.mp3")
    ],
    title="Medicon AI Doctor",
)
iface.launch()