
import hashlib
import matplotlib.pyplot as plt

# Step 1: Input your secret message
text = "secrecy is beautiful"

# Step 2: Hash the message using SHA-256
hash_object = hashlib.sha256(text.encode())
hex_digest = hash_object.hexdigest()

# Step 3: Convert hex digest to a list of integers (0–255)
values = [int(hex_digest[i:i+2], 16) for i in range(0, len(hex_digest), 2)]

# Step 4: Visualize the values as a bar chart
plt.figure(figsize=(10, 4))
plt.bar(range(len(values)), values, color='indigo')
plt.title("Visual Hash of: " + text)
plt.xlabel("Byte Index")
plt.ylabel("Value (0–255)")
plt.tight_layout()
plt.show()
