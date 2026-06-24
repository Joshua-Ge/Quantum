import cirq

q0, q1, q2 = cirq.LineQubit.range(3)

circuit = cirq.Circuit(
    cirq.H(q0),
    cirq.CNOT(q0, q1),
    cirq.CNOT(q1, q2),
    cirq.measure(q0, q1, q2)
)

print(circuit)

sim = cirq.Simulator()
print(sim.run(circuit, repetitions=10))