# takeoverhunter

<p align="center">
  <img src="https://img.shields.io/badge/version-5.0-green.svg" alt="Version">
  <img src="https://img.shields.io/badge/python-3.8+-blue.svg" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-red.svg" alt="License">
  <img src="https://img.shields.io/badge/languages-TR%7CEN-orange.svg" alt="Languages">
  <img src="https://img.shields.io/badge/status-active-brightgreen.svg" alt="Status">
</p>

<p align="center">
  <strong>— a fast, modular and terminal-based subdomain takeover vulnerability scanner —</strong><br>
  <em>built by roottechx · red team operator · responsible disclosure only</em>
</p>

---

## ⚠️ Legal Disclaimer

> **This tool is for educational and authorized security research purposes only.**
> Use it exclusively on systems you own or have explicit written permission to test.
> Unauthorized scanning may violate applicable laws. The author assumes no liability
> for misuse. By running this tool, you accept full legal responsibility for your actions.

---

## 🚀 Features

- **crt.sh integration** — fast subdomain enumeration via certificate transparency logs.
- **dual validation engine** — DNS CNAME check (primary, most reliable) + HTTP fingerprinting (secondary fallback).
- **multithreading** — `ThreadPoolExecutor` powered high-speed scanning (25 concurrent workers by default).
- **smart fingerprinting** — custom vulnerability signatures for GitHub Pages, Heroku, AWS S3, Azure, Shopify, Tumblr, WordPress, Bitbucket, Surge.sh and Netlify.
- **SSRF protection** — regex-based domain validation for safe input handling.
- **stealth terminal UI** — typewriter effect with custom `roottechx@sec:0x0a0a0f$` prompt and colorized output.
- **bilingual support** — full TR/EN language selection at startup — the entire terminal interface adapts to your language.
- **structured json reporting** — professional, metadata-rich JSON output ready for SIEM ingestion and automation.
- **severity levels** — automatic risk classification (HIGH for DNS mismatches, MEDIUM for HTTP fingerprints).
- **zero dependencies bloat** — lightweight, modular, no telemetry, no tracking, no cookies.

---

## 📦 Installation

**1. Clone the repository:**

```bash
git clone https://github.com/rvnroottechx/takeoverhunter.git
cd takeoverhunter
```

**2. Create a virtual environment (recommended):**

```bash
python -m venv venv
source venv/bin/activate
venv\Scripts\activate
```

**3. Install dependencies:**

```bash
pip install -r requirements.txt
```

---

## ⚡ Usage

```bash
python main.py
```

The scanner launches an interactive terminal session:

```
roottechx@sec:0x0a0a0f$ select language / dil seçin (tr/en): en
roottechx@sec:0x0a0a0f$ do you accept these terms and assume legal responsibility? (y/n): y
roottechx@sec:0x0a0a0f$ enter the main domain to scan (e.g., example.com): example.com
roottechx@sec:0x0a0a0f$ target validated: example.com
roottechx@sec:0x0a0a0f$ [+] total 142 unique subdomains found.
roottechx@sec:0x0a0a0f$ do you want to start the scan? (y/n): y
```

---

## 🎯 Supported Services

| Service | Detection Method | Severity |
|---------|------------------|----------|
| GitHub Pages | DNS CNAME + HTTP | HIGH / MEDIUM |
| Heroku | DNS CNAME + HTTP | HIGH / MEDIUM |
| AWS S3 | DNS CNAME + HTTP | HIGH / MEDIUM |
| Azure Websites | DNS CNAME + HTTP | HIGH / MEDIUM |
| Shopify | DNS CNAME + HTTP | HIGH / MEDIUM |
| Tumblr | DNS CNAME + HTTP | HIGH / MEDIUM |
| WordPress.com | DNS CNAME + HTTP | HIGH / MEDIUM |
| Bitbucket | DNS CNAME + HTTP | HIGH / MEDIUM |
| Surge.sh | DNS CNAME + HTTP | HIGH / MEDIUM |
| Netlify | DNS CNAME + HTTP | HIGH / MEDIUM |

---

## 🌐 Language Support

takeoverhunter ships with **native Turkish and English** interfaces. Language is selected at startup and applied across the entire terminal — prompts, warnings, results and reports. This makes it one of the few takeover scanners with full TR/EN parity.

```
roottechx@sec:0x0a0a0f$ dil seçin / select language (tr/en): tr
roottechx@sec:0x0a0a0f$ bu şartları kabul ediyor ve yasal sorumluluğu üstleniyor musunuz? (e/h): e
```

---

## 🧠 How It Works

The scanner uses a **two-stage validation pipeline** to minimize false positives:

**Stage 1 — DNS CNAME Resolution (Primary)**
The tool resolves the `CNAME` record of each subdomain. If the CNAME points to a known dangling-service endpoint (e.g. `*.github.io`, `*.herokuapp.com`), it flags the subdomain as **HIGH severity**. This is the most reliable indicator of a takeoverable asset.

**Stage 2 — HTTP Body Fingerprinting (Secondary)**
If no CNAME is found, the tool issues an HTTPS request and scans the response body for service-specific error signatures (e.g. `"there isn't a github pages site here"`). A match is flagged as **MEDIUM severity**.

```
[subdomain] → DNS CNAME check → (match?) → HIGH
                    ↓ no
              HTTP GET → body fingerprint → (match?) → MEDIUM
                    ↓ no
              → clean
```

---

## 📊 Report Format

Every scan with findings generates a metadata-rich JSON report:

```json
{
  "target": "example.com",
  "language": "en",
  "timestamp": "2026-12-02T14:32:10.482913",
  "scanner_version": "5.0-SAAS",
  "total_subdomains_scanned": 142,
  "vulnerabilities_found": 3,
  "results": [
    {
      "subdomain": "old.example.com",
      "service": "github.io",
      "status": "CNAME Mismatch (Dangling)",
      "method": "DNS",
      "severity": "HIGH"
    }
  ]
}
```

Reports are saved as `roottechx_report_<target>_<timestamp>.json` and are ready for SIEM ingestion, automation pipelines or bug-bounty submission.

---

## ⚙️ Configuration

Edit `config.py` to tune the scanner to your environment:

```python
MAX_WORKERS = 25
TIMEOUT = 5
FINGERPRINTS = {...}
CNAME_TARGETS = [...]
```

---

## 🛡️ Responsible Disclosure

takeoverhunter is built with an ethical core. Every engagement is expected to end with a **report, not a ransom**. The tool includes an explicit legal-consent gate at startup and a bilingual warning banner. This is a research instrument, not an attack weapon.

> *"Built in the dark. Disclosed in the light."*

---

## 📄 License

Distributed under the **MIT License**. See [`LICENSE`](LICENSE) for full details.

---

## 👤 Author

**roottechx** — red team operator · osint · web exploitation

| Channel | Handle |
|---------|--------|
| GitHub | [redteamroottechx](https://github.com/redteamroottechx) |
| guns.lol | [roottechx](https://guns.lol/roottechx) |
| Instagram | [@roottechx](https://instagram.com/roottechx) |

---

<p align="center">
  <em>roottechx · est. 2024 · no logs · no traces · no cookies</em><br>
  <strong>takeoverhunter</strong> — small. fast. real.
</p>
