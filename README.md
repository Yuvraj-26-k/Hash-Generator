# 🔐 Hash Generator v2.0

## File integrity checks

Use Python 3.11 or later to calculate SHA-256 without loading the whole file into memory.

```powershell
python checksum.py installer.exe
python checksum.py installer.exe --check EXPECTED_SHA256
```

Run `python checksum.py` without arguments to open the main menu.

Replace `EXPECTED_SHA256` with the 64-digit digest supplied by a trusted publisher. A mismatch exits with status 1. The digest checks file contents against the expected value. Publisher identity requires separate signature verification.

A colorful Python Command-Line Interface (CLI) application that generates cryptographic hashes using multiple hashing algorithms. Built as a cybersecurity learning project with an interactive interface, animations, progress bars, and report generation.

---

## ✨ Features

- 🔑 Supports 6 hashing algorithms
  - MD5
  - SHA1
  - SHA224
  - SHA256
  - SHA384
  - SHA512

- 🎨 Colorful CLI Interface
- ⏳ Animated Loading Effects
- 📊 Real-time Progress Bar
- 📋 Detailed Hash Report
- 💾 Save Report as `.txt`
- 📅 Automatic Date & Time Stamp
- 🧩 Built using Python Functions
- 🛡️ Beginner-friendly Cybersecurity Project

---

## 📸 Screenshot

<img width="663" height="810" alt="2026-07-16" src="https://github.com/user-attachments/assets/915e5869-38be-470b-97f3-13435fc8bc84" />


---

## 🚀 Installation

Clone the repository

```bash
git clone https://github.com/Yuvraj-26-k/Hash-Generator.git
```

Move into the project

```bash
cd Hash-Generator
```

Run the program

```bash
python hash_generator.py
```

---

## 🖥️ Sample Output

```
========================================
          HASH GENERATOR
========================================

[1] MD5
[2] SHA1
[3] SHA224
[4] SHA256
[5] SHA384
[6] SHA512
[7] Exit

[#] Enter Text :
```

---

## 📂 Project Structure

```
Hash-Generator/
│
├── hash_generator.py
├── README.md
└── hash_generator.png
```

---

## 🛠️ Technologies Used

- Python 3
- hashlib
- datetime
- os
- time

---

## 📚 Concepts Practiced

- Python Functions
- File Handling
- Modules
- Cryptographic Hashing
- CLI Development
- Progress Bar Animation
- String Formatting
- User Input Validation

---

## ⚠️ Note

This project is developed for **educational purposes** to understand cryptographic hash functions. It is **not intended for password cracking or malicious activities**.

---

## 👨‍💻 Author

**Yuvraj Singh**

Cybersecurity & Ethical Hacking Student

GitHub:
https://github.com/Yuvraj-26-k

---

## ⭐ If you like this project

Give this repository a ⭐ on GitHub!
