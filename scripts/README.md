# Python Investigation Scripts

This folder contains Python scripts developed and used during the picoCTF 2023 UnforgottenBits digital forensics investigation.

## 1. decode_phi.py

**Purpose:** Decodes the Phinary-encoded data recovered from the slack space of `1.txt`.

The script processes the encoded data and recovers the cryptographic parameters required for the final decryption:

- Salt
- AES key
- Initialization vector (IV)

**Execution:**

```bash
python3 decode_phi.py
```

## 2. generate_candidates.py

**Purpose:** Generates possible Steghide passphrase combinations using League of Legends champion names.

The script:

- Loads champion information from `champions.json`.
- Normalizes champion names.
- Excludes the two champion names already identified from the investigation clues.
- Generates ordered combinations of two additional champion names.
- Saves the possible passphrases to `candidates.txt`.

**Execution:**

```bash
python3 generate_candidates.py
```

**Input required:** `champions.json` containing League of Legends champion data.

**Output:** `candidates.txt`, containing the generated passphrase candidates.

## Requirements

- Python 3
- League of Legends champion data in JSON format (`champions.json`).

These scripts support specific stages of the investigation and were used alongside forensic tools such as Sleuth Kit, Steghide, StegSeek and OpenSSL.
