# MacTool

**A lightweight Python CLI tool for viewing network interface MAC addresses and identifying MAC address vendors through OUI lookup.**

MacTool is a command-line application written in Python that helps users inspect the MAC addresses of their system's network interfaces and identify the vendor associated with a MAC address.

The project is designed with simplicity and modularity in mind, making it useful as a small networking utility and a learning project for Python development.

## ✨ Features

- **System MAC Address Viewer** — Displays MAC addresses associated with the system's network interfaces.
- **OUI Vendor Lookup** — Identifies the vendor associated with a given MAC address.
- **MAC Address Normalization** — Converts MAC address input into a standardized uppercase, colon-separated format.
- **Interactive CLI Menu** — Provides a simple menu-driven interface.
- **Modular Code Structure** — Separates system interface handling, MAC analysis, and application logic.

## 🛠️ Built With

- **Python** — Core programming language.
- **psutil** — Retrieves network interface information.
- **mac-vendor-lookup** — Provides MAC address vendor lookup functionality.

## 📁 Project Structure

```text
MacTool/
│
├── main.py
├── requirements.txt
│
└── modules/
    ├── __init__.py
    ├── system_mac.py
    └── analyze_mac.py
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/alirzagitdev/MacTool.git
```

### 2. Navigate to the project directory

```bash
cd MacTool
```

### 3. Create a virtual environment (Recommended)

```bash
python -m venv .venv
```

Activate it:

**Windows:**
```bash
.venv\Scripts\activate
```

**Linux / macOS:**
```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🚀 Usage

Run the application from the project's root directory:

```bash
python main.py
```

After launching, you will see the interactive menu:

```text
==================================================
                  MacTool v0.2
==================================================
1.Show MacAddress Interfaces System
2.Find OUI Mac Address
3.Exit
==================================================
Choice:
```

### Available Options

| Option | Description |
|---|---|
| 1 | Display MAC addresses of system network interfaces. |
| 2 | Look up the vendor associated with a MAC address. |
| 3 | Exit the application. |

## 🖥️ Requirements

- Python installed on your system.
- Internet access may be required depending on the vendor lookup library's database setup.
- Required Python packages listed in `requirements.txt`.

## 🗺️ Roadmap

MacTool is an evolving project. Planned improvements may include:

- [ ] Improved MAC address validation.
- [ ] More robust error handling.
- [ ] Better terminal output and user experience.
- [ ] Additional MAC address analysis features.
- [ ] Unit tests.
- [ ] Further improvements to the project structure and documentation.

## 🎯 Project Goals

The main goals of MacTool are:

- Building practical Python programming experience.
- Exploring network interface information and MAC addressing.
- Understanding the relationship between MAC addresses, OUIs, and hardware vendors.
- Developing a modular and maintainable command-line application.

## ⚠️ Disclaimer

MacTool is an educational networking utility. Vendor identification depends on the data available to the lookup library and may not always produce a result.

## 👨‍💻 Author

**Alireza Ghofrani**

GitHub: [@alirzagitdev](https://github.com/alirzagitdev)

---

**MacTool v0.2** — A small project, built step by step. 🚀
