# GitHub Setup Instructions

## Step 1: Create GitHub Repository

1. Go to https://github.com/new
2. Repository name: `makty`
3. Description: `🔥 Ultimate OSINT Email Scraper - Multi-threaded, Auto-Reports, Hidden URLs`
4. Public repository
5. DO NOT initialize with README (we have one)
6. Click "Create repository"

## Step 2: Initialize Git

```bash
cd ~/makty-project

# Initialize git
git init

# Add all files
git add .

# First commit
git commit -m "Initial commit: Makty v4.0 - Ultimate OSINT Email Scraper"
```

## Step 3: Connect to GitHub

```bash
# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/makty.git

# Push to GitHub
git branch -M main
git push -u origin main
```

## Step 4: Configure Repository

### Add Topics

Go to repository settings and add topics:
- osint
- email-scraper
- penetration-testing
- security-tools
- reconnaissance
- python
- kali-linux
- bug-bounty
- information-gathering

### Add Description

```
🔥 Ultimate OSINT Email Scraper - Multi-threaded scanning, auto-reports (CSV/HTML/JSON), subdomain enumeration, email validation, hidden URL detection, form scraping. 10x faster than alternatives!
```

### Enable Features

- ✅ Issues
- ✅ Wiki
- ✅ Discussions
- ✅ Projects

## Step 5: Create Releases

### First Release (v4.0)

1. Go to "Releases" → "Create a new release"
2. Tag: `v4.0`
3. Title: `Makty v4.0 - Ultimate Edition`
4. Description:

```markdown
## 🔥 Makty v4.0 - Ultimate Edition

The most advanced OSINT email scraper ever created!

### ✨ Features

- 🚀 Multi-threaded scanning (10x faster)
- 📊 Auto-save reports (CSV, TXT, HTML, JSON)
- 🔍 Hidden URL detection
- 📝 Form scraping
- ✅ Email validation (MX records)
- 📱 Phone number extraction
- 🌐 Subdomain enumeration
- ⏰ Wayback Machine integration
- 💻 GitHub code search
- 🎨 Beautiful HTML reports

### 📥 Installation

```bash
git clone https://github.com/YOUR_USERNAME/makty.git
cd makty
pip3 install -r requirements.txt
python3 makty.py
```

### 🎯 Quick Start

```bash
python3 makty.py
# Select [7] ULTIMATE SCAN
# Enter domain
# Get comprehensive reports!
```

### 📖 Documentation

- [Installation Guide](docs/INSTALLATION.md)
- [Usage Examples](docs/EXAMPLES.md)
- [Contributing](CONTRIBUTING.md)

### 🙏 Credits

Thanks to the OSINT community!
```

5. Attach files:
   - makty.py
   - requirements.txt
   - setup.sh

6. Click "Publish release"

## Step 6: Add README Badges

Update README.md with your username:

```markdown
![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/makty?style=social)
![GitHub forks](https://img.shields.io/github/forks/YOUR_USERNAME/makty?style=social)
![GitHub issues](https://img.shields.io/github/issues/YOUR_USERNAME/makty)
![GitHub license](https://img.shields.io/github/license/YOUR_USERNAME/makty)
```

## Step 7: Create Wiki Pages

### Home

```markdown
# Makty Wiki

Welcome to the Makty documentation!

## Quick Links

- [Installation](Installation)
- [Usage Guide](Usage-Guide)
- [Examples](Examples)
- [FAQ](FAQ)
- [Troubleshooting](Troubleshooting)
```

### Installation

Copy content from docs/INSTALLATION.md

### Usage Guide

Copy content from docs/EXAMPLES.md

### FAQ

```markdown
# Frequently Asked Questions

## Is Makty legal to use?

Yes, when used responsibly and with proper authorization.

## What domains can I scan?

Only domains you own or have explicit permission to test.

## How fast is Makty?

~30 seconds for a full domain scan with all modules.

## What formats are supported?

CSV, TXT, HTML, and JSON.

## Can I use Makty for bug bounty?

Yes! It's perfect for reconnaissance.
```

## Step 8: Enable GitHub Actions

The CI workflow is already configured in `.github/workflows/ci.yml`

It will automatically:
- Test on Python 3.8, 3.9, 3.10, 3.11
- Check syntax
- Verify dependencies

## Step 9: Add Social Preview

1. Go to repository settings
2. Upload a banner image (1280x640px)
3. Suggested text: "Makty - Ultimate OSINT Email Scraper"

## Step 10: Promote Your Project

### Share on:

- Reddit: r/OSINT, r/netsec, r/bugbounty
- Twitter: #OSINT #InfoSec #BugBounty
- LinkedIn: Security groups
- Discord: OSINT servers

### Submit to:

- Awesome OSINT lists
- Kali Linux tools
- Security tool directories

## Maintenance

### Regular Updates

```bash
# Make changes
git add .
git commit -m "Description of changes"
git push origin main

# Create new release for major updates
```

### Respond to Issues

- Check issues daily
- Label appropriately
- Respond within 48 hours
- Close resolved issues

### Accept Pull Requests

- Review code
- Test changes
- Merge if approved
- Thank contributors

## Complete! 🎉

Your Makty project is now GitHub-ready!

Repository URL: `https://github.com/YOUR_USERNAME/makty`
