# Installation Guide

## Quick Install (Recommended)

```bash
# Clone repository
git clone https://github.com/yourusername/makty.git
cd makty

# Install dependencies
pip3 install -r requirements.txt

# Run
python3 makty.py
```

## Manual Installation

### Step 1: Install Python

Makty requires Python 3.8 or higher.

```bash
# Check Python version
python3 --version

# If needed, install Python
sudo apt update
sudo apt install python3 python3-pip
```

### Step 2: Install Dependencies

```bash
pip3 install requests beautifulsoup4 dnspython
```

### Step 3: Download Makty

```bash
wget https://raw.githubusercontent.com/yourusername/makty/main/makty.py
chmod +x makty.py
```

### Step 4: Run

```bash
python3 makty.py
```

## Platform-Specific Instructions

### Kali Linux

```bash
sudo apt update
sudo apt install python3 python3-pip
pip3 install requests beautifulsoup4 dnspython --break-system-packages
python3 makty.py
```

### Ubuntu/Debian

```bash
sudo apt update
sudo apt install python3 python3-pip
pip3 install requests beautifulsoup4 dnspython
python3 makty.py
```

### macOS

```bash
brew install python3
pip3 install requests beautifulsoup4 dnspython
python3 makty.py
```

## Troubleshooting

### "No module named 'dns'"

```bash
pip3 install dnspython
```

### "Permission denied"

```bash
chmod +x makty.py
```

### "Externally managed environment" (Kali Linux)

```bash
pip3 install --break-system-packages requests beautifulsoup4 dnspython
```

## Verification

Test installation:

```bash
python3 makty.py
# Should show the main menu
```

## Updating

```bash
cd makty
git pull origin main
pip3 install -r requirements.txt --upgrade
```

## Uninstallation

```bash
pip3 uninstall requests beautifulsoup4 dnspython
rm -rf makty/
```
