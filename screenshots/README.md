# Investigation Screenshots

This folder contains screenshots documenting the key stages of the picoCTF 2023 UnforgottenBits digital forensics investigation.

## Evidence and Analysis

| Screenshot | Description |
|---|---|
| `01-partition-analysis.png` | Identification of the disk image partition structure using Sleuth Kit. |
| `02-filesystem-directory-listing.png` | Examination of filesystem directory entries and inode information using `fls`. |
| `03-slack-space-recovery.png` | Recovery of file content and slack space from `1.txt` using `icat`. |
| `04-cryptographic-parameter-recovery.png` | Decoding of the recovered slack-space data to obtain cryptographic parameters using Python. |
| `05-candidate-generation.png` | Generation of possible League of Legends champion-name passphrases using Python. |
| `06-stegseek-ledger-extraction.png` | Identification of the correct passphrase and extraction of the encrypted ledger using StegSeek. |
| `07-ledger-decryption.png` | Decryption of the extracted ledger using OpenSSL and the recovered cryptographic parameters. |

These screenshots provide visual evidence of the investigation process, from initial disk image examination to the recovery and decryption of the final ledger.
