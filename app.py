from flask import Flask, request, send_file
import africastalking
import requests
import os

app = Flask(__name__)

# ----------------------
# CONFIGURATION
# ----------------------
AT_USERNAME = os.getenv("AT_USERNAME", "sandbox")   # Replace with your AT username
AT_API_KEY = os.getenv("AT_API_KEY", "your_api_key_here")  # Replace with your AT API key
TERMII_API_KEY = os.getenv("TERMII_API_KEY", "your_termii_api_key_here")

# Africa's Talking Voice Service
africastalking.initialize(AT_USERNAME, AT_API_KEY)
voice = africastalking.Voice

# Your current ngrok URL — update this if ngrok restarts
BASE_URL = "https://c010e0bcb370.ngrok-free.app"

# Audio file mapping
AUDIO_FILES = {
    "1": "why_breast_health.mp3",
    "2": "screenings_checkups.mp3",
    "3": "warning_signs.mp3",
    "4": "myths_facts.mp3",
    "5": "healthy_lifestyle.mp3",
    "6": "encouragement_support.mp3",
    "9": "subscription_offer.mp3",
    "0": "exit.mp3"
}

# ----------------------
# IVR FLOW
# ----------------------

@app.route("/voice", methods=["POST"])
def voice():
    """
    Entry point for the call. Plays the opening audio and collects a single digit from the user.
    """
    response = '<?xml version="1.0" encoding="UTF-8"?><Response>'
    response += f"""
    <GetDigits timeout="10" numDigits="1" callbackUrl="{BASE_URL}/menu" method="POST">
        <Play url="{BASE_URL}/audio/opening_v1.mp3" />
    </GetDigits>
    <Say>We did not get your input, please try again.</Say>
    <Redirect>{BASE_URL}/voice</Redirect>
    </Response>
    """
    return response, 200, {"Content-Type": "application/xml"}


@app.route("/menu", methods=["POST"])
def menu():
    """
    Handles the user's digit selection from the IVR menu.
    """
    print("📞 Incoming POST to /menu")
    print("🔍 Raw request form:", request.form)
    print("📦 Full request data:", request.data.decode("utf-8"))

    # Use request.values to catch both GET and POST just in case
    digit = request.values.get("dtmfDigits")
    caller_number = request.values.get("callerNumber")
    print("✅ Digit received:", digit)
    print("📱 Caller number:", caller_number)

    response = '<?xml version="1.0" encoding="UTF-8"?><Response>'

    if digit in AUDIO_FILES:
        # Play the corresponding audio file
        response += f'<Play url="{BASE_URL}/audio/{AUDIO_FILES[digit]}" />'

        # If user selects subscription
        if digit == "9":
            send_subscription_sms(caller_number)
            response += "<Say>You have been subscribed to receive regular breast health tips by SMS.</Say>"

        # Redirect back to main menu if not exit
        if digit != "0":
            response += f"<Redirect>{BASE_URL}/voice</Redirect>"
    else:
        response += "<Say>Invalid choice, please try again.</Say>"
        response += f"<Redirect>{BASE_URL}/voice</Redirect>"

    response += "</Response>"
    return response, 200, {"Content-Type": "application/xml"}


# ----------------------
# TERMII SMS SUBSCRIPTION
# ----------------------
def send_subscription_sms(phone_number):
    url = "https://v3.api.termii.com/api/sms/send"
    headers = {"Content-Type": "application/json"}
    payload = {
        "to": phone_number,
        "from": "Iyabot",
        "sms": "Thank you for subscribing! You will now receive regular breast health tips and reminders.",
        "type": "plain",
        "api_key": TERMII_API_KEY,
        "channel": "generic"
    }
    try:
        r = requests.post(url, json=payload, headers=headers)
        print("Termii SMS response:", r.json())
    except Exception as e:
        print("Error sending SMS:", e)


# ----------------------
# SERVE AUDIO FILES
# ----------------------
@app.route("/audio/<filename>")
def serve_audio(filename):
    return send_file(f"static/audio/{filename}", mimetype="audio/mpeg")


# ----------------------
if __name__ == "__main__":
    app.run(debug=True, port=5000)

