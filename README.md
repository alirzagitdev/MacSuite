# MacSuite

![MacSuite Banner](assets/macsuite-banner.png)

**One Suite. Multiple Network Tools.**

A lightweight Python CLI toolkit for MAC address and network interface utilities.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Cross--platform-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-In_Development-orange?style=flat-square)

---

## About

**MacSuite** is a Python-based command-line toolkit focused on MAC addresses and network interfaces.

The goal is to bring useful network-related utilities together in one simple, modular, and easy-to-use CLI application.

The project is currently in its early development stage, focusing on network interface inspection and MAC address vendor identification.

## Features

- **Network Interface Viewer** — Displays MAC addresses associated with system network interfaces.
- **MAC Vendor Lookup** — Identifies vendors associated with MAC addresses using OUI lookup.
- **MAC Address Normalization** — Converts supported MAC address formats into a standardized format.
- **Interactive CLI** — Provides a simple menu-driven terminal interface.
- **Modular Architecture** — Separates application logic into independent modules.

## Built With

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| psutil | Network interface information |
| mac-vendor-lookup | MAC vendor identification |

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

Run the application:

```bash
python main.py
```

### Available Options

| Option | Description |
|---|---|
| 1 | Display system network interface MAC addresses |
| 2 | Look up a MAC address vendor |
| 3 | Exit the application |

## Roadmap

MacSuite is an evolving project. Planned improvements include:

- [ ] Additional MAC address utilities
- [ ] More network interface inspection features
- [ ] Improved error handling and validation
- [ ] Enhanced terminal interface
- [ ] Unit testing
- [ ] Further modularization

*Roadmap items are planned features and may not be implemented yet.*

## Project Goals

- Build practical networking utilities using Python.
- Explore MAC addressing and network interfaces.
- Understand the relationship between MAC addresses, OUIs, and hardware vendors.
- Develop a maintainable and extensible CLI toolkit.

## Disclaimer

MacSuite is an educational networking utility. Vendor lookup results depend on the available OUI data and may not always identify a vendor.

## Author

**Alireza Ghofrani**

- GitHub: [@alirzagitdev](https://github.com/alirzagitdev)
- Repository: [MacSuite](https://github.com/alirzagitdev/MacSuite)

---

**MacSuite — One Suite. Multiple Network Tools.** 🚀