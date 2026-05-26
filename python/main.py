import time
from arduino.app_utils import App, Bridge
from arduino.app_bricks.web_ui import WebUI

frequency = {
    "r": 0,
    "C3": 131,
    "D3": 147,
    "E3": 165,
    "F3": 175,
    "G3": 196,
    "A3": 220,
    "B3": 247,
    "C4": 262,
    "D4": 294,
    "E4": 330,
    "F4": 349,
    "G4": 392,
    "A4": 440,
    "Bb4": 466,
    "B4": 494,
    "C5": 523,
    "D5": 587,
    "E5": 659,
    "F5": 698,
    "G5": 784,
    "A5": 880,
    "B5": 988
}

def playNotes(notes, duration=250):
    notes = list(map(lambda x: x.strip(), notes.split(",")))
    frequencies = list(map(lambda x: frequency.get(x, 0), notes))
    print(f"received: {notes} - {frequencies} (duration: {duration}ms)")
    try:
        Bridge.call("playNotes", frequencies, int(duration))
        return {"ok": True, "result": "success"}
    except Exception as e:
        import traceback
        print("Bridge.call failed:", repr(e))
        traceback.print_exc()
        return {"ok": False, "error": repr(e)}

def getNotes():
    return frequency

ui = WebUI()
ui.expose_api("GET", "/play", playNotes)
ui.expose_api("GET", "/notes", getNotes)

def loop():
    time.sleep(10)

App.run()
