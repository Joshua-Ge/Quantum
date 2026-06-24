import cirq
import numpy as np
import pygame
import time

# Initialize pygame mixer for sound playback
pygame.mixer.init(frequency=44100, size=-16, channels=1, buffer=512)

# Map 3 qubits to 8 possible notes (C, D, E, F, G, A, B, C')
note_freqs = {
    0: 261.63,  # C4
    1: 293.66,  # D4
    2: 329.63,  # E4
    3: 349.23,  # F4
    4: 392.00,  # G4
    5: 440.00,  # A4
    6: 493.88,  # B4
    7: 523.25   # C5
}

# Generate a sine wave sound for a note
def play_note(freq, duration=0.4):
    sample_rate = 44100
    n_samples = int(sample_rate * duration)
    buf = np.sin(2 * np.pi * np.arange(n_samples) * freq / sample_rate).astype(np.float32)
    sound = pygame.sndarray.make_sound((buf * 32767).astype(np.int16))
    sound.play()
    time.sleep(duration)

# Quantum part: generate probabilistic melody
def quantum_melody(num_notes=8):
    qubits = [cirq.LineQubit(i) for i in range(3)]  # 3 qubits → 8 notes
    circuit = cirq.Circuit()

    # Put qubits into superposition
    circuit.append([cirq.H(q) for q in qubits])

    # Optional: entangle qubits for richer patterns
    circuit.append(cirq.CNOT(qubits[0], qubits[1]))
    circuit.append(cirq.CNOT(qubits[1], qubits[2]))

    # Measure all qubits to get a note index
    circuit.append([cirq.measure(q, key=f"q{i}") for i, q in enumerate(qubits)])

    simulator = cirq.Simulator()

    melody_indices = []
    for _ in range(num_notes):
        result = simulator.run(circuit)
        # Convert measurement to integer index
        bits = [int(result.measurements[f"q{i}"][0][0]) for i in range(3)]
        note_index = bits[0] * 4 + bits[1] * 2 + bits[2]  # binary → 0-7
        melody_indices.append(note_index)

    return melody_indices

# Play the generated quantum melody
melody = quantum_melody(16)
for note_index in melody:
    freq = note_freqs[note_index]
    play_note(freq)