import cirq
import numpy as np

# three qubits
q0, q1, q2 = cirq.LineQubit.range(3)

circuit = cirq.Circuit()

# prepare a state to teleport (superposition)
circuit.append(cirq.H(q0))

# create Bell pair between q1 and q2
circuit.append([cirq.H(q1), cirq.CNOT(q1, q2)])

# entangle q0 with q1
circuit.append([cirq.CNOT(q0, q1), cirq.H(q0)])

print("Teleportation circuit:")
print(circuit)

# simulate the state vector BEFORE measurement
sim = cirq.Simulator()
result = sim.simulate(circuit)

print("\nFinal state vector:")
print(np.round(result.final_state_vector, 3))