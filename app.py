import streamlit as st
import math
import random

# ------------------ Page Config ------------------
st.set_page_config(
    page_title="Integer Factorization using Shor's Algorithm (PoC)",
    layout="centered"
)

# ------------------ Title & Description ------------------
st.title("🔐 Integer Factorization using Shor's Algorithm (PoC)")
st.write(
    "This web app demonstrates the **logic of Shor’s Algorithm** using a "
    "**quantum-inspired period finding approach**. "
    "It is a Proof of Concept to show how quantum computing can factor integers "
    "and threaten RSA encryption."
)

# ------------------ Shor's Algorithm (PoC Logic) ------------------
def shor_factor(N):
    # Handle invalid and small inputs
    if N <= 3:
        return None

    # Even number case
    if N % 2 == 0:
        return 2, N // 2

    # Pick a random number 'a'
    a = random.randint(2, N - 2)

    # Check gcd
    g = math.gcd(a, N)
    if g > 1:
        return g, N // g

    # Period finding (classical simulation of quantum step)
    r = 1
    while pow(a, r, N) != 1:
        r += 1
        if r > N:
            return None

    # Period must be even
    if r % 2 != 0:
        return None

    # Compute potential factors
    x = pow(a, r // 2, N)
    p = math.gcd(x - 1, N)
    q = math.gcd(x + 1, N)

    if p > 1 and q > 1 and p * q == N:
        return p, q

    return None

# ------------------ User Input ------------------
number = st.number_input(
    "Enter a number to factor:",
    min_value=2,
    step=1
)

# ------------------ Button Action ------------------
if st.button("Factor Number"):
    if number <= 3:
        st.warning("⚠️ Please enter a **composite number greater than 3**.")
    else:
        with st.spinner("Running Shor's Algorithm logic..."):
            result = shor_factor(int(number))

        if result:
            st.success(f"✅ Factors of {number}: {result}")
        else:
            st.warning("❌ Could not find factors. Try another composite number.")

# ------------------ Footer ------------------
st.markdown("---")
st.markdown(
    "**Note:** This is a *Proof of Concept*. "
    "Due to current quantum hardware limitations, "
    "the algorithm is demonstrated using a quantum-inspired simulation."
)
