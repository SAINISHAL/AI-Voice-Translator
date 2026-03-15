import gradio as gr

def voice_to_voice():
   return True 
    
    
def audio_trancription():
    return True


def text_translation():
    return True


def text_to_speech():
    return True

audio_input=gr.Audio(
    sources=["microphone"],
    type="filepath"
)
    
demo=gr.Interface(    
    fn=voice_to_voice,
    inputs=audio_input,
    outputs=[gr.Audio(label="Sapnish"),gr.Audio(label="Turkish"),gr.Audio(label="Japanese")]
)
if __name__=="__main__":
    demo.launch()