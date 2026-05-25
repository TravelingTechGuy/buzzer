# ▶️ Buzzer

Using the Modulino Buzzer to play a tune

## Process

1. User types notes into web app
1. Web app submits raw notes to Python
1. Python conversts notes to frequencies and sends a list of frequencies to the sketch
1. The sketch receives the frequencies as a vector, and plays each for a specified duration (currently a constant at 250ms)




