from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.compiler import transpile
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

# Create a circuit with 1 qubit and 1 classical bit
qc = QuantumCircuit(1, 1)

# Put the qubit into superposition
qc.h(0)

# Measure the qubit
qc.measure(0, 0)

# Use a simulator backend
sim = AerSimulator()

# Compile the circuit for the backend
compiled = transpile(qc, sim)

# Run the circuit
job = sim.run(compiled, shots=1000)
result = job.result()

# Get measurement results
counts = result.get_counts()

print("Measurement results:", counts)

# Plot histogram
plot_histogram(counts)
plt.show()