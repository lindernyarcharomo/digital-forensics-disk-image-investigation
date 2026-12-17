# digital-forensics-disk-image-investigation
A digital forensics investigation involving disk image analysis, filesystem examination, steganography and cryptographic decryption using Linux forensic tools
## Project Overview
This project documents a digital forensics investigation conducted as part of the picoCTF 2023 UnforgottenBits challenge.
The investigation involved examining a forensic disk image to identify and recover relevant digital evidence. The process included disk partition analysis, filesystem examination, recovery of hidden information, steganographic analysis and cryptographic decryption.
The investigation was conducted using Kali Linux and various digital forensics tools, with Python scripting used to assist in decoding recovered information.

## Objective
To examine the supplied disk image, identify relevant digital artefacts, recover hidden information and analyse the recovered evidence to determine the final challenge flag.

## Investigation Environment
- **Operating System:** Kali Linux
- **Challenge:** picoCTF 2023 – UnforgottenBits
- **Category:** Digital Forensics
- **Difficulty:** Hard

## Tools and Technologies
The following tools and technologies were used during the investigation:

|           Tool                           |           Purpose                                                   |
|------------------------------------------|---------------------------------------------------------------------|
| Kali Linux                               | Operating system used for the investigation.                        |
| Sleuth Kit (mmls)                        | Examining disk partitions and identifying partition offsets.        |
| Sleuth Kit (fsstat)                      | Examining filesystem information and metadata.                      |
| Sleuth Kit (fls)                         | Listing filesystem entries and identifying relevant files.          |
| Sleuth Kit (istat)                       | Examining inode metadata and file allocation details.               |
| Sleuth Kit (icat)                        | Extracting file content from the disk image, including slack space. |
| Steghide                                 | Extracting hidden data from bitmap images.                          |
| Stegseek                                 | Testing candidate passphrases against steganographic data.          |
| Python                                   | Processing recovered information and decoding hidden data.          |
| OpenSSL / Python cryptographic libraries | Supporting cryptographic decryption and analysis.                   |
| Strings                                  | Identifying readable text within recovered data.                    |


