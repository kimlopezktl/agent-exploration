
from dotenv import load_dotenv
import os

# Load the API keys into environment variables from the .env file BEFORE importing tools
# Set override=True to ensure that the .env file values take precedence over existing environment variables
load_dotenv(override=True)

from google import genai
import gradio as gr
from styles import THEME, CSS, HEAD, build_header_html
from data_science.gemini.types import GeminiModelType
from tools import tools, handle_tool_call
from context import TWIN_SYSTEM_PROMPT, PROMPT_EXAMPLES

# Initialize the client
client = genai.Client()

class GeminiChat:
    def __init__(self):
        self.interaction_id = None
        
    def chat_with_tools_with_handler(self, message, history, max_rounds=5):
            if not history:
                self.interaction_id = None  # Reset interaction ID for a new conversation
                
            next_input = message
            reply = ""
                
            for _ in range(max_rounds):
                stream = client.interactions.create(
                    model=GeminiModelType.GEMINI_35_FLASH_LITE,
                    system_instruction=TWIN_SYSTEM_PROMPT,
                    input=next_input,
                    previous_interaction_id=self.interaction_id,
                    generation_config={"thinking_level": "minimal"},
                    stream=True,
                    tools=tools,
                )
                active_calls = {}
                for event in stream:
                    if event.event_type in ["interaction.created", "interaction.completed"]:
                        self.interaction_id = event.interaction.id
                    elif event.event_type == "step.start" and event.step.type == "function_call":
                        active_calls[event.index] = {
                            "id": event.step.id,
                            "name": event.step.name,
                            "args": ""
                        }
                    elif event.event_type == "step.delta":
                        if event.delta.type == "arguments_delta" and event.index in active_calls:
                            active_calls[event.index]["args"] += event.delta.arguments
                        elif event.delta.type == "text":
                            reply += event.delta.text
                            yield reply
                
                if not active_calls:
                    return # Model answered with text only, so we're done
            
                print("Streaming response with tools...", flush=True)
                next_input = handle_tool_call(active_calls.values())
                    
                print("Results to send back to Gemini: ", next_input, flush=True)
                
if __name__ == "__main__":
    gc = GeminiChat()
    gr.ChatInterface(gc.chat_with_tools_with_handler, examples=PROMPT_EXAMPLES).launch(theme=THEME, css=CSS, head=HEAD, inbrowser=True)