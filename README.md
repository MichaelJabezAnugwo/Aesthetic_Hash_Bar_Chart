# Visual Hash Generator

A Python script that turns any text into a bar chart of its SHA-256 hash.

## What it does

1. Takes a text input
2. Hashes it with SHA-256
3. Splits the hash into 32 bytes, each with a value from 0 to 255
4. Draws one bar per byte

![Bar chart of a SHA-256 hash](img.png)

## Hashing is not encryption

Encryption is reversible with the right key. Hashing is one-way: there is no key, and the original text can't be decrypted from the hash.

An earlier version of this project called this "aesthetic encryption". I corrected it because the difference matters in security.

## Try this

Run the script with `secrecy is beautiful`, then with `Secrecy is beautiful`. One changed letter produces a completely different chart. This is called the avalanche effect.

## Run it

```bash
pip install matplotlib
python hash_visualizer.py
```

Change the `text` variable to use your own input.
