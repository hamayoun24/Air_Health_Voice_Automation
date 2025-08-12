import gradio as gr
from app.main import VoiceAssistant
from app.chat.chat_input import Chat

# Initialize assistants
voice_assistant = VoiceAssistant()
text_assistant = Chat()

def handle_voice(history):
    """Handles voice input and updates chat history."""
    try:
        question, response = voice_assistant.assistant()
        history.append((f"You: {question}", f"Assistant: {response}"))
    except Exception as e:
        history.append(("Error", f"Voice processing failed: {str(e)}"))
    return history

def handle_text(text, history):
    """Handles text input and updates chat history."""
    if not text.strip():
        return history, ""
    
    try:
        response = text_assistant.chat_input(text)
        history.append((f"You: {text}", f"Assistant: {response}"))
    except Exception as e:
        history.append(("Error", f"Text processing failed: {str(e)}"))
    
    return history, ""

def chat_interface():
    """Creates a Gradio interface for the assistant."""
    with gr.Blocks() as demo:
        gr.Markdown("## 🤖 **Voice & Chat Assistant** - Air Health Marketplace")

        state = gr.State([])  # Stores chat history
        chat_display = gr.Chatbot(label="Conversation History")

        with gr.Row():
            voice_btn = gr.Button("🎤 Speak")  
            text_input = gr.Textbox(label="Type your query", placeholder="Type here...")
            send_btn = gr.Button("Send")

        # Event Listeners
        voice_btn.click(fn=handle_voice, inputs=[state], outputs=[chat_display])
        send_btn.click(fn=handle_text, inputs=[text_input, state], outputs=[chat_display, text_input])

    return demo

if __name__ == "__main__":
    chat_interface().launch()
