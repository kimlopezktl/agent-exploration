
from dotenv import load_dotenv
import os

# Load local .env variables BEFORE importing tools (do not override platform env vars)
load_dotenv()

from google import genai
import gradio as gr
from styles import THEME, CSS, HEAD
from data_science.gemini.types import GeminiModelType
from tools import tools, handle_tool_call
from context import TWIN_SYSTEM_PROMPT, PROMPT_EXAMPLES

# Initialize the client
client = genai.Client()


class GeminiChat:
    def chat_with_tools_with_handler(self, message, history, interaction_id=None, max_rounds=5):
        if not history:
            interaction_id = None  # Reset interaction ID for a new conversation

        next_input = message
        reply = ""

        for _ in range(max_rounds):
            stream = client.interactions.create(
                model=GeminiModelType.GEMINI_35_FLASH_LITE,
                system_instruction=TWIN_SYSTEM_PROMPT,
                input=next_input,
                previous_interaction_id=interaction_id,
                generation_config={"thinking_level": "low"},
                stream=True,
                tools=tools,
            )
            active_calls = {}
            for event in stream:
                if event.event_type in ["interaction.created", "interaction.completed"]:
                    interaction_id = event.interaction.id
                elif event.event_type == "step.start" and event.step.type == "function_call":
                    active_calls[event.index] = {
                        "id": event.step.id,
                        "name": event.step.name,
                        "args": "",
                    }
                elif event.event_type == "step.delta":
                    if event.delta.type == "arguments_delta" and event.index in active_calls:
                        active_calls[event.index]["args"] += event.delta.arguments
                    elif event.delta.type == "text":
                        reply += event.delta.text
                        yield reply, interaction_id

            if not active_calls:
                return  # Model answered with text only, so we're done

            print("Streaming response with tools...", flush=True)
            next_input = handle_tool_call(active_calls.values())

            print("Results to send back to Gemini: ", next_input, flush=True)


if __name__ == "__main__":
    gc = GeminiChat()
    with gr.Blocks() as demo:
        interaction_state = gr.State(None)
        gr.ChatInterface(
            gc.chat_with_tools_with_handler,
            additional_inputs=[interaction_state],
            additional_outputs=[interaction_state],
            examples=[[prompt, None] for prompt in PROMPT_EXAMPLES],
        )

    demo.launch(
        theme=THEME,
        css=CSS,
        head=HEAD,
        server_name=os.getenv("GRADIO_SERVER_NAME", "0.0.0.0"),
        server_port=int(os.getenv("PORT", os.getenv("GRADIO_SERVER_PORT", "7860"))),
    )