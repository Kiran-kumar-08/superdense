# backend.py
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram

def create_superdense_circuit(message="00"):
    """
    Creates a Quantum Circuit for Superdense Coding.
    
    Args:
        message (str): A 2-bit string ('00', '01', '10', '11') to be encoded.
        
    Returns:
        QuantumCircuit: The circuit implementing the protocol.
    """
    # We need a 2-qubit circuit with 2 classical bits for the final measurement
    qc = QuantumCircuit(2, 2)

    # Step 1: Alice and Bob create an entangled Bell pair.
    # Alice gets qubit 0, Bob gets qubit 1.
    qc.h(0)      # Put Alice's qubit in superposition
    qc.cx(0, 1)  # CNOT gate with Alice as control and Bob as target
    qc.barrier() # A visual separator for clarity

    # Step 2: Alice encodes her 2-bit message onto her qubit (qubit 0).
    if message[1] == "1":  # Check the right-most bit
        qc.x(0)
    if message[0] == "1":  # Check the left-most bit
        qc.z(0)
    qc.barrier()

    # Step 3: Alice sends her qubit to Bob. Bob now has both qubits
    # and performs the decoding operation.
    qc.cx(0, 1)  # CNOT gate
    qc.h(0)      # Hadamard gate
    qc.barrier()

    # Step 4: Bob measures both qubits to read the message.
    qc.measure(0, 0)
    qc.measure(1, 1)
    
    return qc

def simulate_circuit(qc):
    """Simulates the given quantum circuit and returns the result."""
    simulator = AerSimulator()
    job = simulator.run(qc, shots=1, memory=True) # Run once to get one clear result
    result = job.result()
    # The memory=True gives us the direct output bitstring
    decoded_message = result.get_memory()[0]
    return decoded_message

# This part is for testing the backend directly
if __name__ == "__main__":
    MESSAGE_TO_SEND = "10"
    
    # Create the circuit for the message
    my_circuit = create_superdense_circuit(MESSAGE_TO_SEND)
    print("Quantum Circuit for sending '" + MESSAGE_TO_SEND + "':")
    print(my_circuit)
    
    # Simulate it
    received_message = simulate_circuit(my_circuit)
    
    print(f"\nAlice sent:    {MESSAGE_TO_SEND}")
    print(f"Bob received:  {received_message}")
    
    assert MESSAGE_TO_SEND == received_message
    print("\nProtocol successful! 🎉")