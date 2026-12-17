# Disk Image Investigation
A digital forensics investigation involving disk image analysis, filesystem examination, steganography and cryptographic decryption using Linux forensic tools
## 1.0 Project Overview
This project documents a digital forensics investigation conducted as part of the picoCTF 2023 UnforgottenBits challenge.
The investigation involved examining a forensic disk image to identify and recover relevant digital evidence. The process included disk partition analysis, filesystem examination, recovery of hidden information, steganographic analysis and cryptographic decryption.
The investigation was conducted using Kali Linux and various digital forensics tools, with Python scripting used to assist in decoding recovered information.

### 1.1 Objective
To examine the supplied disk image, identify relevant digital artefacts, recover hidden information and analyse the recovered evidence to determine the final challenge flag.

### 1.2 Investigation Environment
- **Operating System:** Kali Linux
- **Challenge:** picoCTF 2023 – UnforgottenBits
- **Category:** Digital Forensics
- **Difficulty:** Hard

## 2.0 Tools and Technologies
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

## 3.0 Investigation Methodology

The investigation followed a systematic forensic approach to examine the supplied disk image, identify relevant digital artefacts and recover hidden information.

### 3.1 Disk Image Preparation and Verification
- Created a dedicated working directory for the investigation.
- Downloaded and extracted the supplied compressed disk image.
- Verified the integrity of the extracted image using SHA-256 hashing.

### 3.2 Disk Partition Analysis
- Used `mmls` to examine the disk image partition layout.
- Identified the relevant Linux partition and its starting sector.
- Established the partition offset required for subsequent filesystem analysis.

### 3.3 Filesystem Examination
- Used `fsstat` to examine filesystem metadata and characteristics.
- Used `fls` to navigate directory entries and identify relevant files.
- Examined inode information using `istat`.
- Investigated file content and potential remnants using `icat`, including filesystem slack space.

### 3.4 Digital Artefact Analysis
- Examined recovered files, notes, email artefacts and IRC logs for investigative clues.
- Identified references to steganography and cryptographic techniques.
- Analysed the recovered information to establish the next stages of the investigation.

### 3.5 Steganographic Analysis
- Examined bitmap images using Steghide to identify embedded data.
- Used Stegseek and a candidate passphrase list to recover hidden data from an image that required further passphrase analysis.
- Extracted the encrypted files for subsequent examination.

### 3.6 Cryptographic Analysis and Decryption
- Investigated the recovered encrypted files and cryptographic parameters.
- Processed information recovered from filesystem slack space using a Python script.
- Derived the required cryptographic parameters.
- Used the recovered parameters to decrypt the encrypted ledger.

### 3.7 Final Evidence Recovery
- Examined the decrypted ledger and its contents.
- Identified the information required to establish the final challenge result.
- Documented the findings and the investigative process.

## 4.0 Key Findings and Technical Analysis
The investigation revealed several digital artefacts that contributed to the recovery of the hidden encrypted ledger.

### 4.1 Disk Partition and Filesystem Identification
The disk image contained multiple partitions, including a Linux filesystem partition. The partition offset was identified using `mmls`, allowing subsequent filesystem examination using the Sleuth Kit tools.

### 4.2 Filesystem Artefacts and Slack Space
Examination of the user's home directory revealed notes, email artefacts and IRC logs containing investigative clues.
The first note (`1.txt`) contained additional data within its filesystem slack space. This data was extracted using `icat` with the slack-space option and subsequently analysed to recover cryptographic parameters. 

### 4.3 Steganographic Data Recovery
Several bitmap images were identified in the user's gallery directory. Steghide revealed encrypted files embedded within the images.
One image required additional passphrase analysis. A candidate wordlist was generated using League of Legends champion names. Stegseek identified a matching passphrase, enabling the recovery of an additional encrypted ledger file.

### 4.4 Cryptographic Parameter Recovery
The extracted slack-space data was processed using a Python script (`decode_phi.py`). This revealed the cryptographic parameters required for decryption, including the salt, encryption key and initialization vector (IV).

### 4.5 Final Evidence Recovery
The recovered cryptographic parameters were used to decrypt the encrypted ledger. The resulting plaintext contained account-related information, leading to the successful recovery of the challenge flag.

### 4.6 Investigation Outcome
The investigation successfully demonstrated how disk image analysis, filesystem artefact examination, steganography, scripting and cryptographic analysis can be combined to recover concealed digital information.

## 5.0 Conclusion
The UnforgottenBits investigation demonstrated how digital forensic techniques can be used to examine disk images, identify relevant filesystem artefacts and recover concealed information.
By combining disk partition analysis, filesystem examination, steganography, Python scripting and cryptographic decryption, the investigation successfully recovered the hidden encrypted ledger and established the final challenge result.
The exercise reinforced the importance of systematic evidence examination, analytical reasoning and understanding how different forensic techniques can complement one another.

## 6.0 Lessons Learned
Through this investigation, I strengthened my practical understanding of:
- Disk image examination and partition analysis.
- Filesystem structures, inode metadata and slack space.
- Recovery and analysis of hidden data using steganography.
- Developing candidate wordlists for passphrase analysis.
- Python scripting for processing recovered information.
- Cryptographic concepts and AES decryption.
- Documenting forensic procedures and investigative findings.
