
from flask import Flask, jsonify, render_template
import serial
import threading
import json
import time

app = Flask(__name__)

# CHANGE THIS TO YOUR ARDUINO COM PORT
ARDUINO_PORT = "COM3"
BAUD_RATE = 9600

latest_data = {
    "gas": 0,
    "status": "CONNECTING",
    "connected": False
}

def read_arduino():

    global latest_data

    try:
        arduino = serial.Serial(
            ARDUINO_PORT,
            BAUD_RATE,
            timeout=1
        )

        # Arduino resets when serial port opens
        time.sleep(2)

        print("Arduino connected!")

        while True:

            line = arduino.readline().decode(
                "utf-8", errors="ignore"
            ).strip()

            if not line:
                continue

            try:
                data = json.loads(line)

                latest_data = {
                    "gas": data["gas"],
                    "status": data["status"],
                    "connected": True
                }

                print(latest_data)

            except (json.JSONDecodeError, KeyError):
                continue

    except serial.SerialException as error:

        print("Arduino connection error:", error)

        latest_data["connected"] = False
        latest_data["status"] = "DISCONNECTED"

def start_reader():
    thread = threading.Thread(
        target=read_arduino,
        daemon=True
    )
    thread.start()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/data")
def get_data():
    return jsonify(latest_data)

if __name__ == "__main__":

    start_reader()

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False
    )

