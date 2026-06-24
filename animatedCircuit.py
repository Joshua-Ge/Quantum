from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.compiler import transpile
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector, plot_histogram
import matplotlib.pyplot as plt
import numpy as np

sim = AerSimulator()

steps = 6
angle = np.pi / 12   # small rotation each step

for i in range(steps):
    qc = QuantumCircuit(1,1)

    # Apply rotation multiple times
    qc.ry(angle * i, 0)

    # Save state before measurement
    state = Statevector.from_instruction(qc)

    # Measure
    qc.measure(0,0)

    compiled = transpile(qc, sim)
    result = sim.run(compiled, shots=1000).result()
    counts = result.get_counts()

    print(f"\nStep {i}")
    print("Counts:", counts)

    # Show Bloch sphere
    plot_bloch_multivector(state)
    plt.show()

    # Show measurement distribution
    plot_histogram(counts)
    plt.show()

"""Step 0
Counts: {'0': 1000}

Step 1
Counts: {'0': 986, '1': 14}

Step 2
Counts: {'0': 930, '1': 70}

Step 3
Counts: {'1': 152, '0': 848}

Step 4
Counts: {'0': 718, '1': 282}

Step 5
Counts: {'0': 652, '1': 348}"""

"""Step 0
Counts: {'0': 1000}

Step 1
Counts: {'0': 980, '1': 20}

Step 2
Counts: {'0': 934, '1': 66}

Step 3
Counts: {'0': 859, '1': 141}

Step 4
Counts: {'0': 755, '1': 245}

Step 5
Counts: {'0': 603, '1': 397}"""