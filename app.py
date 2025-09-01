from flask import Flask, request
import africastalking
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

AT_USERNAME = os.getenv("AT_USERNAME")
AT_API_KEY = os.getenv("AT_API_KEY")

# Initialize Africa's Talking
africastalking.initialize(AT_USERNAME, AT_API_KEY)

# Get the Voice service
voice = africastalking.Voice

app = Flask(__name__)

@app.route("/voice", methods=["POST"])
def voice_handler():
    isActive = request.values.get("isActive")

    if isActive == "1":  
        # Call is active → respond with menu
        response = '<?xml version="1.0" encoding="UTF-8"?>'
        response += '<Response>'
        response += '<Say>Welcome to IyaBot. For emergency support, press 1. For health tips, press 2. For nearest clinic guidance, press 3.</Say>'
        response += '<GetDigits timeout="30" finishOnKey="#">'
        response += '<Say>Please press a number to continue.</Say>'
        response += '</GetDigits>'
        response += '</Response>'
        return response, 200, {"Content-Type": "application/xml"}

    else:  
        # Call has ended
        print("Call has ended.")
        return "OK", 200

if __name__ == "__main__":
    app.run(port=5000, debug=True)

