from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_histogram, plot_bloch_multivector
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from collections import Counter
import csv

class QuantumLabApp:
    def __init__(self):
        # default simulator; will switch automatically if qubits > 20
        self.sim = AerSimulator()

    def run(self):
        print("Welcome to QuantumLabApp!")
        while True:
            print("\nChoose an experiment:")
            print("1 - Single qubit superposition")
            print("2 - Bell state entanglement (2 qubits)")
            print("3 - Rotation experiment (iterative angles)")
            print("4 - Visualise previous CSV results")
            print("5 - Exit")
            choice = input("Enter your choice (1-5): ")
            
            if choice == '1':
                self.single_qubit_superposition()
            elif choice == '2':
                self.bell_entanglement()
            elif choice == '3':
                self.rotation_experiment()
            elif choice == '4':
                filename = input("Enter CSV filename to load (e.g., quantum_results.csv): ")
                self.visualise_csv(filename)
            elif choice == '5':
                print("Exiting QuantumLabApp. Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")
    
    # --- Experiments ---
    def single_qubit_superposition(self):
        self.run_experiment(1, self._superposition_circuit)

    def bell_entanglement(self):
        self.run_experiment(2, self._bell_circuit)

    def rotation_experiment(self):
        qubits = int(input("Number of qubits (1 or more): "))
        steps = int(input("Number of rotation steps: "))
        angles = np.linspace(0, np.pi, steps)
        for i, angle in enumerate(angles):
            print(f"\nStep {i+1}, rotation angle {angle:.2f}")
            self.run_experiment(qubits, self._rotation_circuit, angle=angle)
    
    # --- Circuit builders ---
    def _superposition_circuit(self, qubits, **kwargs):
        qc = QuantumCircuit(qubits, qubits)
        for q in range(qubits):
            qc.h(q)
        qc.measure(range(qubits), range(qubits))
        return qc

    def _bell_circuit(self, qubits, **kwargs):
        qc = QuantumCircuit(qubits, qubits)
        qc.h(0)
        qc.cx(0,1)
        qc.measure(range(qubits), range(qubits))
        return qc

    def _rotation_circuit(self, qubits, angle=0, **kwargs):
        qc = QuantumCircuit(qubits, qubits)
        for q in range(qubits):
            qc.ry(angle, q)
        qc.measure(range(qubits), range(qubits))
        return qc

    # --- Core experiment runner ---
    def run_experiment(self, qubits, circuit_func, **kwargs):
        # choose simulation method based on qubit count
        if qubits <= 20:
            self.sim = AerSimulator(method='statevector')
            full_visual = True
        else:
            print(f"Warning: qubits={qubits} > 20, using QASM simulation only.")
            self.sim = AerSimulator(method='qasm')
            full_visual = False

        qc = circuit_func(qubits, **kwargs)
        compiled = transpile(qc, self.sim)
        result = self.sim.run(compiled, shots=2000).result()
        counts = result.get_counts()
        print("Measurement results:", counts)

        # Plot histogram
        plot_histogram(counts)
        plt.show()

        # Bloch sphere only for single-qubit circuits
        if full_visual and qubits == 1:
            state = Statevector.from_instruction(qc.remove_final_measurements())
            plot_bloch_multivector(state)
            plt.show()

        # Save CSV
        save_csv = input("Save results to CSV? (y/n): ").lower()
        if save_csv == 'y':
            filename = input("Enter CSV filename (default: quantum_results.csv): ") or "quantum_results.csv"
            self.save_counts_to_csv(counts, filename)

    # --- CSV utilities ---
    def save_counts_to_csv(self, counts, filename="quantum_results.csv"):
        with open(filename, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(["Bitstring", "Count"])
            for bitstring, count in counts.items():
                writer.writerow([bitstring, count])
        print(f"Saved results to {filename}")

    def load_counts_from_csv(self, filename="quantum_results.csv"):
        df = pd.read_csv(filename)
        counts = dict(zip(df['Bitstring'], df['Count']))
        return counts

    def visualise_csv(self, filename="quantum_results.csv"):
        counts = self.load_counts_from_csv(filename)
        print(f"Loaded {len(counts)} outcomes from {filename}")

        while True:
            print("\nChoose visualisation type:")
            print("1 - Top 10 outcomes")
            print("2 - Hamming weight distribution")
            print("3 - Per-qubit probability heatmap")
            print("4 - Back to main menu")
            choice = input("Enter your choice (1-4): ")
            
            if choice == '1':
                self.plot_top_counts(counts)
            elif choice == '2':
                self.plot_hamming_weight(counts)
            elif choice == '3':
                self.plot_qubit_probabilities(counts)
            elif choice == '4':
                break
            else:
                print("Invalid choice. Try again.")

    # --- Visualisations ---
    def plot_top_counts(self, counts, top_n=10):
        top_counts = dict(sorted(counts.items(), key=lambda x: x[1], reverse=True)[:top_n])
        print("Top outcomes:", top_counts)
        plt.figure(figsize=(8,4))
        plt.bar(top_counts.keys(), top_counts.values())
        plt.xlabel("Bitstring")
        plt.ylabel("Counts")
        plt.title("Top outcomes")
        plt.xticks(rotation=45)
        plt.show()

    def plot_hamming_weight(self, counts):
        weighted_counts = Counter()
        for s, c in counts.items():
            weighted_counts[s.count('1')] += c
        plt.figure(figsize=(6,4))
        plt.bar(weighted_counts.keys(), weighted_counts.values())
        plt.xlabel("Number of 1s in bitstring (Hamming weight)")
        plt.ylabel("Counts")
        plt.title("Hamming weight distribution")
        plt.show()

    def plot_qubit_probabilities(self, counts):
        num_qubits = len(list(counts.keys())[0])
        probabilities = np.zeros(num_qubits)
        total_shots = sum(counts.values())
        for bitstring, count in counts.items():
            for i, bit in enumerate(bitstring):
                if bit == '1':
                    probabilities[i] += count / total_shots
        plt.figure(figsize=(10,2))
        sns.heatmap(probabilities.reshape(1,-1), annot=True, cmap='Blues', cbar=True)
        plt.xlabel("Qubit index")
        plt.title("Probability of qubit being 1")
        plt.show()


# --- Run the app ---
if __name__ == "__main__":
    app = QuantumLabApp()
    app.run()