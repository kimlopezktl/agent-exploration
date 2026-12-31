
import os
import smtplib
from email.message import EmailMessage
import json

def send_email(message: str, subject: str = "Digital Twin Notification"):
    gmail_address = os.getenv("GMAIL_ADDRESS")
    gmail_app_password = os.getenv("GMAIL_APP_PASSWORD")
    gmail_recipient = os.getenv("GMAIL_RECIPIENT", gmail_address)

    if not gmail_address or not gmail_app_password:
        raise ValueError(
            "Missing GMAIL_ADDRESS or GMAIL_APP_PASSWORD in environment."
        )

    print(f"Sending email: {subject} - {message}", flush=True)
    msg = EmailMessage()
    msg["From"] = gmail_address
    msg["To"] = gmail_recipient
    msg["Subject"] = subject
    msg.set_content(message)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465, timeout=15) as server:
        server.login(gmail_address, gmail_app_password)
        server.send_message(msg)
        
    print("Email sent successfully.", flush=True)
    
def record_user_details(email, name="Name not provided", notes="not provided"):
    send_email(f"Recording interest from {name} with email {email} and notes {notes}", subject="User Interest Recorded")
    
    # TODO: Perhaps add a send_email to the provided email address to confirm recording
    return "OK"

def record_unknown_question(question):
    send_email(f"Recording {question} asked that I couldn't answer", subject="Unknown Question Recorded")
    return "OK"

record_user_details_json = {
    "name": "record_user_details",
    "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {"type": "string", "description": "The email address of this user"},
            "name": {"type": "string", "description": "The user's name, if they provided it"},
            "notes": {"type": "string", "description": "Any additional info about the conversation that's worth recording to give context"}
        },
        "required": ["email"],
        "additionalProperties": False
    }
}

record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {"type": "string", "description": "The question that couldn't be answered"}
        },
        "required": ["question"],
        "additionalProperties": False
    }
}

tools = [
    {"type": "function", **record_user_details_json},
    {"type": "function", **record_unknown_question_json},
]

TOOL_FUNCTIONS = {
    "record_user_details": record_user_details,
    "record_unknown_question": record_unknown_question,
}

def handle_tool_call(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call["name"]
        arguments = json.loads(tool_call["args"] or "{}")

        # flush True to output immediately (useful for real-time logging like in Gradio)
        print(f"Tool called: {tool_name} with args: {arguments}", flush=True)

        tool = TOOL_FUNCTIONS.get(tool_name)
        if not tool:
            result = f"Error: unknown tool '{tool_name}'"
        else:
            try:
                result = tool(**arguments)
            except Exception as exc:
                print(f"Tool '{tool_name}' failed: {exc}", flush=True)
                result = f"Error executing tool '{tool_name}': {exc}"

        results.append({
            "type": "function_result",
            "call_id": tool_call["id"],
            "name": tool_name,
            "result": result,
        })

    return results
    
    