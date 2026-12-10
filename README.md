# MacSuite

\<p align="center">   \<img src="assets/Logo.png" alt="MacSuite Banner" width="800"> \</p>

\<h3 align="center">One Suite. Multiple Network Tools.\</h3>

\<p align="center">   A lightweight Python CLI toolkit for MAC address and network interface utilities. \</p>

\<p align="center">   \<img src="[https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge\&logo=python\&logoColor=white)" alt="Python 3.10+">   \<img src="[https://img.shields.io/badge/Platform-Cross--platform-lightgrey?style=for-the-badge](https://img.shields.io/badge/Platform-Cross--platform-lightgrey?style=for-the-badge)" alt="Cross-platform">   \<img src="[https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge](https://img.shields.io/badge/Status-In%20Development-orange?style=for-the-badge)" alt="In Development"> \</p>

---

## About

**MacSuite** is a Python-based command-line toolkit focused on MAC addresses and network interfaces.

The project aims to bring useful network-related utilities together in one simple, modular, and easy-to-use CLI application.

MacSuite is currently in its early development stage, with its initial features focused on inspecting local network interface MAC addresses and identifying MAC address vendors through OUI lookup.

## Features

- **Network Interface Viewer** — Displays MAC addresses associated with system network interfaces.
- **MAC Vendor Lookup** — Identifies the vendor associated with a MAC address using OUI lookup.
- **MAC Address Normalization** — Converts supported MAC address input formats into a standardized uppercase format.
- **Interactive CLI** — Provides a simple menu-driven terminal interface.
- **Modular Architecture** — Keeps application logic and utility modules separated.

## Built With

| Technology        | Purpose                                  |
| ----------------- | ---------------------------------------- |
| Python            | Core programming language                |
| psutil            | Retrieving network interface information |
| mac-vendor-lookup | MAC address vendor identification        |

## Project Structure

```text
MacSuite/
│
├── main.py
├── requirements.txt
│
└── modules/
    ├── __init__.py
    ├── system_mac.py
    └── analyze_mac.py
```

## Getting Started

### Prerequisites

- Python 3.10 or newer
- pip
- Internet access may be required for vendor lookup, depending on the lookup library's database setup.

### Installation

**1. Clone the repository**

```bash
git clone https://github.com/alirzagitdev/MacSuite.git
```

**2. Navigate to the project directory**

```bash
cd MacSuite
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment**

Windows:

```powershell
.venv\Scripts\activate
```

Linux / macOS:

```bash
source .venv/bin/activate
```

**5. Install dependencies**

```bash
python -m pip install -r requirements.txt
```

## Usage

Run MacSuite from the project root directory:

```bash
python main.py
```

The interactive menu currently provides these options:

| Option | Description                                        |
| ------ | -------------------------------------------------- |
| 1      | Display MAC addresses of system network interfaces |
| 2      | Look up the vendor associated with a MAC address   |
| 3      | Exit the application                               |

## Roadmap

MacSuite is an evolving project. Planned improvements include:

- [ ] Additional MAC address utilities
- [ ] More network interface inspection features
- [ ] Improved error handling and input validation
- [ ] Enhanced terminal interface
- [ ] Unit testing
- [ ] Further modularization and documentation

*Planned features are not necessarily implemented yet.*

## Project Goals

- Build practical networking utilities with Python.
- Explore MAC addressing and network interface information.
- Understand the relationship between MAC addresses, OUIs, and hardware vendors.
- Develop a modular and maintainable command-line toolkit.

## Disclaimer

MacSuite is an educational networking utility. Vendor lookup results depend on the available OUI data and may not always identify a vendor.

## Author

**Alireza Ghofrani**

- GitHub: [@alirzagitdev](https://github.com/alirzagitdev)
- Repository: [MacSuite](https://github.com/alirzagitdev/MacSuite)

---

\<p align="center">   \<b>MacSuite\</b>\<br>   One Suite. Multiple Network Tools. 🚀 \</p>
