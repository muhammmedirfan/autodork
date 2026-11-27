# AutoDorking 🕵️‍♂️

**AutoDorking** is an automated Google Dorking reconnaissance tool built with Python. It helps cybersecurity professionals and bug bounty hunters quickly gather publicly available information about a target domain.

## ✨ Features
- Automated execution of common security-focused Google Dorks.
- Finds exposed PDFs, log files, admin panels, and directory listings.
- Saves findings to a clean text report.
- Color-coded terminal output for easy reading.

## 🛠️ Installation

### 1. Clone the repository
```bash
git clone https://github.com/muhammmedirfan/autodork.git
cd autodork
```

### 2. Install dependencies
```bash
pip3 install googlesearch-python
```

### 3. Make it execute as a system command (Optional)
```bash
sudo cp autodork.py /usr/local/bin/autodork
sudo chmod +x /usr/local/bin/autodork
```

## 🚀 Usage

Run the tool directly with Python:
```bash
python3 autodork.py
```

Or, if you installed it as a system command:
```bash
autodork
```

## ⚠️ Disclaimer
> [!CAUTION]
> This tool is intended for educational purposes and authorized security testing only. Always ensure you have explicit permission before scanning or gathering information on a target domain. The author is not responsible for any misuse or damage caused by this tool.
