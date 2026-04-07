import random
import time
import sounddevice as sd
import numpy as np

def get_voice_wavelength():
    print("Please speak into the microphone...")
    duration = 3  # seconds
    sample_rate = 44100
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1)
    sd.wait()  # Wait until recording is finished
    signal = recording.flatten()
    return np.fft.fftfreq(len(signal), 1/sample_rate), np.fft.fft(signal)


def generate_obstacles(num_obstacles):
    return [random.randint(1, 100) for _ in range(num_obstacles)]


def game_loop():
    print("Welcome to the Voice Wavelength Obstacle Game!\n")
    print("Try to use your voice wavelength to pass the obstacles!\n")
    obstacles = generate_obstacles(5)
    print(f"Obstacles generated: {obstacles}")
    score = 0

    while True:
        freqs, wavelengths = get_voice_wavelength()
        wavelength = np.abs(wavelengths[np.argmax(np.abs(wavelengths))])
        print(f"Your current wavelength: {wavelength}\n")

        if any(obstacle <= wavelength for obstacle in obstacles):
            print("Obstacle passed successfully!\n")
            score += 1
            obstacles = generate_obstacles(5)  # regenerate obstacles
            print(f"New obstacles: {obstacles}\n")
        else:
            print("You hit an obstacle! Game Over!\n")
            break

    print(f"Your final score: {score}")
    
if __name__ == '__main__':
    game_loop()