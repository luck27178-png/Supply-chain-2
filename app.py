import streamlit as st
import hashlib
import datetime

# -----------------------------
# Blockchain Class
# -----------------------------
class Block:
    def __init__(self, index, timestamp, data, previous_hash):
        self.index = index
        self.timestamp = timestamp
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_string = str(self.index) + str(self.timestamp) + str(self.data) + str(self.previous_hash)
        return hashlib.sha256(block_string.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, str(datetime.datetime.now()), {"role": "Genesis Block"}, "0")

    def get_latest_block(self):
        return self.chain[-1]

    def add_block(self, new_data):
        prev_block = self.get_latest_block()
        new_block = Block(len(self.chain), str(datetime.datetime.now()), new_data, prev_block.hash)
        self.chain.append(new_block)

# -----------------------------
# Streamlit App
# -----------------------------
st.set_page_config(page_title="Blockchain Supply Chain Tracker", layout="wide")

st.title("🔗 Blockchain-based Supply Chain Tracker")

# Initialize blockchain in session state
if "blockchain" not in st.session_state:
    st.session_state.blockchain = Blockchain()
    st.session_state.product_id = "PROD001"  # Default Product ID
    st.session_state.customer_name = "CustomerX"  # Default Customer Name

roles = ["Farmer", "Wholesaler", "Distributor", "Retailer", "Customer"]

st.sidebar.header("Add Supply Chain Step")
role = st.sidebar.selectbox("Select Role", roles)
info = st.sidebar.text_area("Enter Details (e.g., location, notes)")
submit = st.sidebar.button("Add Transaction")

if submit:
    data = {
        "Product ID": st.session_state.product_id,
        "Customer": st.session_state.customer_name,
        "Role": role,
        "Info": info
    }
    st.session_state.blockchain.add_block(data)
    st.success(f"✅ Transaction by {role} added to blockchain.")

# -----------------------------
# Display Blockchain
# -----------------------------
st.subheader("📜 Supply Chain Journey")

for block in st.session_state.blockchain.chain:
    with st.expander(f"Block {block.index}"):
        st.write("**Timestamp:**", block.timestamp)
        st.write("**Data:**", block.data)
        st.write("**Hash:**", block.hash)
        st.write("**Previous Hash:**", block.previous_hash)

# -----------------------------
# Final Summary
# -----------------------------
if st.button("Generate Supply Chain Summary"):
    st.subheader("📝 Supply Chain Summary")
    journey = []
    for block in st.session_state.blockchain.chain[1:]:  # Skip genesis
        journey.append(f"{block.data['Role']} → {block.data['Info']}")
    summary = f"Product **{st.session_state.product_id}** ordered by **{st.session_state.customer_name}** followed this journey:\n\n" + " → ".join(journey)
    st.info(summary)
