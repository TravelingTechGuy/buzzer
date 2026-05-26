# ▶️ Buzzer

Using the Modulino Buzzer to play a tune on the Arduino Uno Q.

## Process

1. User types notes, and duration (default 250ms) into web app
1. Web app submits raw notes, and duration to Python over HTTP to the `/play` route
1. Python converts notes to frequencies, and sends a `list` of frequencies, and the duration to the sketch
1. The sketch receives the frequencies as a `vector`, and plays each for a specified duration
1. The Python also exposes a `/notes` route, that shares the frequency for each note (FFU)
