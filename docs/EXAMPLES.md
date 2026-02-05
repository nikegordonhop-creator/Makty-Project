# Usage Examples

## Basic Examples

### Example 1: Quick Domain Scan

```bash
python3 makty.py
# Select: [1] Domain Scraper
# Enter domain: example.com
# Depth: 2
```

**Output:**
- Emails found on main domain
- Emails from linked pages
- Hidden emails in JavaScript

### Example 2: Find Subdomains

```bash
python3 makty.py
# Select: [2] Subdomain Finder
# Enter domain: example.com
```

**Output:**
- www.example.com
- mail.example.com
- api.example.com
- etc.

### Example 3: Ultimate Scan (Recommended)

```bash
python3 makty.py
# Select: [7] ULTIMATE SCAN
# Enter domain: example.com
```

**Output:**
- All emails from all sources
- 4 report files automatically saved
- ~/makty_reports/example_com_TIMESTAMP/

## Advanced Examples

### Example 4: Historical Email Search

```bash
python3 makty.py
# Select: [3] Wayback Machine
# Enter domain: example.com
```

Finds emails from archived versions of the website.

### Example 5: GitHub Code Search

```bash
python3 makty.py
# Select: [4] GitHub Code Search
# Enter domain: example.com
```

Searches GitHub repositories for emails related to the domain.

### Example 6: Email Validation

```bash
python3 makty.py
# Select: [5] Email Validator
# Enter: john@example.com, fake@test123.com
```

**Output:**
- Valid: john@example.com (MX verified)
- Invalid: fake@test123.com (No MX record)

### Example 7: Generate Email Patterns

```bash
python3 makty.py
# Select: [6] Email Pattern Generator
# Domain: company.com
# Names: John Doe, Jane Smith
```

**Output:**
```
john@company.com
doe@company.com
john.doe@company.com
jdoe@company.com
johnd@company.com
john_doe@company.com
jane@company.com
smith@company.com
jane.smith@company.com
jsmith@company.com
janes@company.com
jane_smith@company.com
```

## Real-World Scenarios

### Scenario 1: Penetration Testing

**Goal:** Find contact emails for responsible disclosure

```bash
python3 makty.py
# Select: [7] ULTIMATE SCAN
# Domain: target-company.com
```

**Result:**
- security@target-company.com
- admin@target-company.com
- Contact information for disclosure

### Scenario 2: OSINT Investigation

**Goal:** Profile a company's employees

```bash
# Step 1: Find subdomains
python3 makty.py → [2] → company.com

# Step 2: Scrape all subdomains
python3 makty.py → [1] → careers.company.com

# Step 3: Generate patterns
python3 makty.py → [6] → Known employee names
```

### Scenario 3: Bug Bounty

**Goal:** Map attack surface

```bash
# Find all subdomains and emails
python3 makty.py
# Select: [7] ULTIMATE SCAN
# Domain: bugbounty-target.com
```

**Use results for:**
- Subdomain takeover checks
- Contact point discovery
- Scope validation

### Scenario 4: Marketing Research

**Goal:** Find decision makers

```bash
# Generate executive email patterns
python3 makty.py
# Select: [6]
# Domain: competitor.com
# Names: CEO Name, CTO Name, CMO Name
```

## Output Examples

### CSV Output (emails.csv)

```csv
Email,Domain,Username
john@example.com,example.com,john
jane@example.com,example.com,jane
admin@example.com,example.com,admin
```

### TXT Output (emails.txt)

```
admin@example.com
jane@example.com
john@example.com
```

### HTML Report

Beautiful formatted report with:
- Statistics dashboard
- Email table
- Phone numbers
- Hidden URLs
- Forms found

### JSON Output (full_data.json)

```json
{
  "domain": "example.com",
  "timestamp": "20240205_143022",
  "emails": {
    "valid": ["john@example.com"],
    "invalid": [],
    "disposable": [],
    "role_based": ["admin@example.com"]
  },
  "phones": ["+1-555-123-4567"],
  "hidden_urls": ["https://example.com/api"],
  "stats": {
    "total": 10,
    "valid": 8,
    "invalid": 2
  }
}
```

## Tips & Tricks

### Tip 1: Start with Ultimate Scan

For best results, always start with option [7] ULTIMATE SCAN.

### Tip 2: Check HTML Report

The HTML report (`report.html`) provides the best visualization.

### Tip 3: Validate Before Using

Always validate emails before using them for outreach.

### Tip 4: Respect Rate Limits

The tool includes delays to respect target servers.

### Tip 5: Use for Multiple Domains

Run scans on multiple related domains for complete coverage.

## Common Use Cases

1. **Security Research** - Find security contacts
2. **OSINT** - Profile organizations
3. **Bug Bounty** - Map attack surface
4. **Marketing** - Lead generation
5. **Recruitment** - Find candidates
6. **Journalism** - Source discovery
