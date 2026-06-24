from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.compiler import transpile
from qiskit.visualization import plot_histogram
import matplotlib.pyplot as plt

sim = AerSimulator()

qc = QuantumCircuit(2,2)

# Prepare unknown state on qubit 0
qc.h(0)        # superposition

# Try to "clone" it onto qubit 1
qc.cx(0,1)

qc.measure([0,1],[0,1])

compiled = transpile(qc, sim)
result = sim.run(compiled, shots=2000).result()
counts = result.get_counts()

print(counts)
plot_histogram(counts)
plt.show()