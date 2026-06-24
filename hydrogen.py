import cirq
import numpy as np

# two qubits represent a tiny molecular model
q0, q1 = cirq.LineQubit.range(2)

def make_circuit(theta):
    return cirq.Circuit(
        cirq.H(q0),
        cirq.CNOT(q0, q1),
        cirq.ry(theta)(q0),
        cirq.CNOT(q0, q1),
    )

# pretend Hamiltonian for H2 (toy model numbers)
Z = np.array([[1,0],[0,-1]])
I = np.eye(2)

H = np.kron(Z, I) + np.kron(I, Z) + 0.5*np.kron(Z, Z)

sim = cirq.Simulator()

def energy(theta):
    circuit = make_circuit(theta)
    result = sim.simulate(circuit)
    state = result.final_state_vector
    return np.real(np.conj(state) @ (H @ state))

# scan angles to find lowest energy
angles = np.linspace(0, 2*np.pi, 100)
energies = [energy(a) for a in angles]

best_angle = angles[np.argmin(energies)]
best_energy = min(energies)

print("Best angle:", best_angle)
print("Lowest energy:", best_energy)