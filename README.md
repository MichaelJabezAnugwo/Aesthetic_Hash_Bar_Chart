
```markdown
# Visual Hash Generator

This is a simple Python script that transforms a text input into a visual representation using SHA-256 hashing and matplotlib.

## 🔍 What It Does

- Takes a string input (e.g., "secrecy is beautiful")
- Hashes it using the SHA-256 algorithm
- Converts the hexadecimal hash into a list of integers
- Visualizes the hash as a bar chart

This is part of an ongoing exploration into **aesthetic encryption** — using cryptographic data as a source for abstract visual expression.

## Requirements

- Python 3.x
- matplotlib

Install matplotlib with:

```bash
pip install matplotlib
```

## How to Run

1. Open the script in your Python environment
2. Change the `text` variable to any string you want to visualize
3. Run the script
4. A bar chart will appear showing the numeric pattern of the hash

## Example

Input:
```
"secrecy is beautiful"
```

Output:  
A 32-bar chart where each bar represents a byte of the SHA-256 hash.

![img.png](img.png)

## Inspiration

This project is part of a broader concept called **aesthetic encryption** — reimagining encrypted data not as something to decode, but something to experience.

---

Feel free to remix, expand, or build on this idea.