# Makty Project Structure

```
makty/
├── .github/
│   └── workflows/
│       └── ci.yml              # GitHub Actions CI/CD
├── docs/
│   ├── INSTALLATION.md         # Installation guide
│   ├── EXAMPLES.md             # Usage examples
│   └── API.md                  # API documentation (future)
├── examples/
│   └── sample_output/          # Sample reports
├── .gitignore                  # Git ignore rules
├── CONTRIBUTING.md             # Contribution guidelines
├── LICENSE                     # MIT License
├── README.md                   # Main documentation
├── SECURITY.md                 # Security policy
├── makty.py                    # Main application
├── requirements.txt            # Python dependencies
└── setup.sh                    # Setup script
```

## File Descriptions

### Root Files

- **makty.py** - Main application with all functionality
- **requirements.txt** - Python package dependencies
- **setup.sh** - Automated installation script
- **README.md** - Project overview and documentation
- **LICENSE** - MIT License
- **CONTRIBUTING.md** - Guidelines for contributors
- **SECURITY.md** - Security policy and reporting
- **.gitignore** - Files to exclude from git

### Documentation (docs/)

- **INSTALLATION.md** - Detailed installation instructions
- **EXAMPLES.md** - Usage examples and scenarios
- **API.md** - API documentation (future feature)

### GitHub (.github/)

- **workflows/ci.yml** - Continuous Integration workflow

### Examples (examples/)

- Sample output files
- Example reports
- Test cases

## Key Components

### makty.py Structure

```python
# Core Functions
- banner()                      # Display banner
- extract_emails()              # Email extraction
- extract_phones()              # Phone extraction
- extract_hidden_urls()         # Hidden URL detection
- extract_form_data()           # Form scraping

# Validation
- validate_email_mx()           # MX record check
- validate_email_format()       # Format validation
- is_disposable()               # Disposable email check
- is_role_based()               # Role-based check

# Scanning
- scrape_page_ultimate()        # Deep page scraping
- domain_scraper_threaded()     # Multi-threaded domain scan
- subdomain_enum_fast()         # Fast subdomain enumeration

# External Sources
- wayback_search()              # Wayback Machine
- github_search()               # GitHub code search
- bing_search()                 # Bing search

# Export
- export_csv()                  # CSV export
- export_txt()                  # TXT export
- export_html()                 # HTML report
- export_json()                 # JSON export

# Main
- main_menu()                   # Interactive menu
- main()                        # Main loop
```

## Dependencies

### Required
- requests (HTTP library)
- beautifulsoup4 (HTML parsing)
- dnspython (DNS resolution)

### Optional
- None (all features included in core)

## Output Structure

```
~/makty_reports/
└── example_com_20240205_143022/
    ├── emails.csv              # Spreadsheet format
    ├── emails.txt              # Plain text list
    ├── report.html             # HTML report
    └── full_data.json          # Complete data
```

## Development

### Adding New Features

1. Add function to makty.py
2. Update main_menu() if needed
3. Add to README.md features list
4. Update EXAMPLES.md with usage
5. Test thoroughly
6. Submit PR

### Code Organization

- Keep functions focused and small
- Use descriptive names
- Add docstrings for complex functions
- Follow PEP 8 style guide

## Testing

### Manual Testing

```bash
python3 makty.py
# Test each module
# Verify output files
# Check for errors
```

### Automated Testing (Future)

- Unit tests for core functions
- Integration tests for workflows
- Performance benchmarks

## Deployment

### GitHub Release

1. Update version in makty.py
2. Update CHANGELOG
3. Create git tag
4. Push to GitHub
5. Create release with binaries

### Distribution

- GitHub releases
- PyPI package (future)
- Docker image (future)

## Maintenance

### Regular Tasks

- Update dependencies
- Fix reported bugs
- Add requested features
- Update documentation
- Security patches

### Version Numbering

Format: MAJOR.MINOR.PATCH

- MAJOR: Breaking changes
- MINOR: New features
- PATCH: Bug fixes
