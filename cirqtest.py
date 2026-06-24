import cirq
import numpy as np

#create a qubit
q0, q1 = cirq.LineQubit.range(2)
q00, q01 = cirq.LineQubit.range(2)

#build a circuit
circuit = cirq.Circuit(
    cirq.H(q0),          # handmade gate
    cirq.CNOT(q0,q1),
    cirq.measure(q0,q1)     # measure
)

circuit2 = cirq.Circuit(
    cirq.H(q00),
    cirq.CNOT(q00, q01),
    cirq.measure(q00,q01)
)

print("circuit")
print(circuit)

print("circuit 2")
print(circuit2)

simulate = cirq.Simulator()
simulate2 = cirq.Simulator()
result = simulate.run(circuit,repetitions=10)
result1 = simulate.run(circuit,repetitions=10)
result2 = simulate.run(circuit,repetitions=10)

print("results:")
print(result, "}= 1")
print(result1, "}= 2")
print(result2, "}= 3")