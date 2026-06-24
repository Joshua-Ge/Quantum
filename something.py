from numba import njit, prange
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector
import matplotlib.pyplot as plt

qc = QuantumCircuit(1)
qc.h(0)   # superposition

state = Statevector.from_instruction(qc)

plot_bloch_multivector(state)
plt.show()