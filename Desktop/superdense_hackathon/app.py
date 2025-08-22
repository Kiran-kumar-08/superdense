# app.py
import streamlit as st
from backend import create_superdense_circuit, simulate_circuit
# This line imports the functions from your other file

st.set_page_config(layout="wide")

st.title("⚛️ Quantum Superdense Coding Simulator")
st.write("A demonstration of sending two classical bits of information using only one quantum bit.")

# --- SIDEBAR FOR USER INPUT ---
st.sidebar.header("Sender's Controls (Alice)")
message_to_send = st.sidebar.radio(
    "Select a 2-bit message to send:",
    ('00', '01', '10', '11'),
    horizontal=True
)

send_button = st.sidebar.button("Send Quantum Message ✉️")

# --- MAIN PANEL FOR RESULTS ---
st.header("Protocol Simulation")

if send_button:
    # 1. Create the quantum circuit based on the user's message
    qc = create_superdense_circuit(message_to_send)
    
    # 2. Simulate the circuit to get Bob's result
    with st.spinner("Simulating quantum transmission..."):
        received_message = simulate_circuit(qc)

    st.subheader("Results")
    col1, col2 = st.columns(2)
    with col1:
        st.success(f"Alice sent the message: `{message_to_send}`")
    with col2:
        if message_to_send == received_message:
            st.success(f"Bob successfully received the message: `{received_message}`")
        else:
            st.error(f"Error! Bob received `{received_message}` but expected `{message_to_send}`")

    st.subheader("Quantum Circuit Diagram")
    st.write("This is the circuit that was executed. Notice how the gates in the 'Alice' section change based on your message.")
    
    # Draw the circuit and display it
    fig = qc.draw(output='mpl', style='iqp') # 'iqp' is a nice style
    st.pyplot(fig)

else:
    st.info("Select a message in the sidebar and click 'Send Quantum Message' to begin.")