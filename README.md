# 🔥 Makty - Ultimate OSINT Email Scraper

<div align="center">

![Version](https://img.shields.io/badge/version-4.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.8+-green.svg)
![License](https://img.shields.io/badge/license-MIT-orange.svg)
![Platform](https://img.shields.io/badge/platform-Linux-lightgrey.svg)

**The most advanced email scraping tool for OSINT investigations**

[Features](#-features) • [Installation](#-installation) • [Usage](#-usage) • [Documentation](#-documentation) • [Contributing](#-contributing)

</div>

---

## 📋 Overview

Makty is a professional-grade OSINT tool designed for security researchers, penetration testers, and OSINT investigators. It combines multiple advanced techniques to discover and validate email addresses from various sources.

### 🎯 Key Highlights

- **10x Faster** - Multi-threaded scanning with concurrent execution
- **Auto-Reports** - Generates CSV, TXT, HTML, and JSON reports automatically
- **Email Validation** - MX record verification and format validation
- **Hidden Content** - Extracts emails from JavaScript, comments, and hidden fields
- **Form Scraping** - Analyzes forms and extracts email inputs
- **Multiple Sources** - Wayback Machine, GitHub, search engines, and more

---

## ✨ Features

### Core Capabilities

- 🚀 **Multi-threaded Scanning** - 10-20 concurrent threads for maximum speed
- 🔍 **Deep Web Scraping** - Extracts emails from visible and hidden content
- 🌐 **Subdomain Enumeration** - Fast DNS enumeration with API integration
- 📧 **Email Validation** - MX record checking and disposable email detection
- 📱 **Phone Extraction** - Finds phone numbers in multiple formats
- 🔗 **Hidden URL Detection** - Discovers URLs in JavaScript and comments
- 📝 **Form Analysis** - Extracts and analyzes web forms

### Advanced Features

- **Wayback Machine Integration** - Search archived versions of websites
- **GitHub Code Search** - Find emails in repositories and commits
- **Multiple Search Engines** - Google, Yandex, Bing support
- **Email Pattern Generator** - Generate potential emails from names
- **Smart Filtering** - Remove fake, disposable, and role-based emails
- **WHOIS Lookup** - Extract registrant information

### Export Formats

- 📊 **CSV** - Spreadsheet format for Excel/Google Sheets
- 📄 **TXT** - Plain text list
- 🌐 **HTML** - Beautiful formatted reports with statistics
- 📦 **JSON** - Complete structured data

---

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Linux (Kali Linux recommended)
- Internet connection

### Quick Install

```bash
# Clone the repository
git clone https://github.com/yourusername/makty.git
cd makty

# Install dependencies
pip3 install -r requirements.txt

# Make executable
chmod +x makty.py

# Run
python3 makty.py
```

### Manual Installation

```bash
# Install required packages
pip3 install requests beautifulsoup4 dnspython

# Download Makty
wget https://raw.githubusercontent.com/yourusername/makty/main/makty.py

# Run
python3 makty.py
```

---

## 💡 Usage

### Quick Start

```bash
python3 makty.py
```

### Modules

#### 1. Domain Scraper (Multi-threaded)
Scrapes emails from a domain with deep crawling and hidden content extraction.

```bash
# Select option [1]
# Enter domain: example.com
# Depth: 2
```

#### 2. Subdomain Finder
Fast subdomain enumeration using DNS and Certificate Transparency.

```bash
# Select option [2]
# Enter domain: example.com
```

#### 3. Wayback Machine Search
Search historical snapshots for old/deleted emails.

```bash
# Select option [3]
# Enter domain: example.com
```

#### 4. GitHub Code Search
Find emails in GitHub repositories and code.

```bash
# Select option [4]
# Enter domain: example.com
```

#### 5. Email Validator
Validate email addresses with MX record checking.

```bash
# Select option [5]
# Enter emails: user@example.com, test@test.com
```

#### 6. Email Pattern Generator
Generate potential email addresses from names.

```bash
# Select option [6]
# Enter domain: example.com
# Enter names: John Doe, Jane Smith
```

#### 7. Ultimate Scan ⭐ (Recommended)
Runs all modules and generates comprehensive reports.

```bash
# Select option [7]
# Enter domain: example.com
# Wait for completion
# Check: ~/makty_reports/example_com_TIMESTAMP/
```

---

## 📊 Output

### Report Structure

```
~/makty_reports/example_com_20240205_143022/
├── emails.csv          # Spreadsheet format
├── emails.txt          # Plain list
├── report.html         # Beautiful HTML report
└── full_data.json      # Complete structured data
```

### HTML Report Features

- Statistics dashboard with metrics
- Email table with domain breakdown
- Phone numbers list
- Hidden URLs discovered
- Forms analyzed
- Timestamp and scan information

---

## 🎯 Use Cases

### Security Research
- Reconnaissance for penetration testing
- Attack surface mapping
- Contact discovery

### OSINT Investigations
- People search and profiling
- Company research
- Digital footprint analysis

### Marketing & Sales
- Lead generation
- Contact discovery
- Competitor analysis

### Bug Bounty
- Subdomain enumeration
- Contact point discovery
- Scope validation

---

## 🛡️ Legal & Ethical Use

**IMPORTANT:** This tool is for legal and ethical use only.

✅ **Allowed:**
- Testing your own domains
- Authorized penetration testing
- OSINT research with permission
- Educational purposes

❌ **Not Allowed:**
- Unauthorized access
- Spamming or harassment
- Illegal data collection
- Violating terms of service

**Always:**
- Obtain proper authorization
- Respect robots.txt
- Follow local laws and regulations
- Use responsibly

---

## 📖 Documentation

### Command Line Options

```bash
python3 makty.py                    # Interactive mode
python3 makty.py --help             # Show help
python3 makty.py --version          # Show version
```

### Configuration

Reports are saved to `~/makty_reports/` by default. Each scan creates a timestamped folder.

### Email Validation

Makty validates emails using:
- Format validation (regex)
- MX record verification (DNS)
- Disposable email detection
- Role-based email detection

### Performance

- **Speed:** ~30 seconds for full domain scan
- **Threads:** 10-20 concurrent threads
- **Coverage:** Main domain + subdomains + historical data

---

## 🔧 Advanced Usage

### Custom Wordlist for Subdomains

Edit the wordlist in the code to add custom subdomain names.

### Proxy Support

Configure proxy in the session object for anonymity.

### Rate Limiting

Adjust sleep timers to respect target rate limits.

---

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Setup

```bash
git clone https://github.com/yourusername/makty.git
cd makty
pip3 install -r requirements-dev.txt
```

---

## 📝 Changelog

### v4.0 (Latest)
- ✨ Multi-threaded scanning (10x faster)
- ✨ Auto-save reports in 4 formats
- ✨ Hidden URL detection
- ✨ Form scraping
- ✨ Email validation with MX records
- ✨ Phone number extraction
- ✨ Wayback Machine integration
- ✨ GitHub code search
- ✨ Beautiful HTML reports

### v3.0
- Subdomain enumeration
- Deep web scraping
- Enhanced email extraction

### v2.0
- Multiple search engines
- WHOIS lookup
- Export to JSON

### v1.0
- Initial release
- Basic domain scraping

---

## 🐛 Known Issues

- GitHub API rate limiting (60 requests/hour without token)
- Some sites may block automated requests
- CAPTCHA pages cannot be bypassed

---

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Author

**Makty OSINT Tool**

- GitHub: [@yourusername](https://github.com/yourusername)
- Website: [your-website.com](https://your-website.com)

---

## 🙏 Acknowledgments

- BeautifulSoup4 for HTML parsing
- Requests library for HTTP
- DNSPython for DNS resolution
- Certificate Transparency logs (crt.sh)
- Wayback Machine API
- GitHub API

---

## ⭐ Star History

If you find this tool useful, please consider giving it a star!

---

## 📞 Support

- 📧 Email: support@example.com
- 💬 Issues: [GitHub Issues](https://github.com/yourusername/makty/issues)
- 📖 Wiki: [Documentation](https://github.com/yourusername/makty/wiki)

---

## 🔒 Security

Found a security vulnerability? Please email security@example.com instead of using the issue tracker.

---

<div align="center">

**Made with ❤️ for the OSINT community**

[⬆ Back to Top](#-makty---ultimate-osint-email-scraper)

</div>
# Makty-Project
# Makty-Project
