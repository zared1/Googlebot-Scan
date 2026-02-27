# Googlebot Scan

A minimal Python script that compares a webpage’s response when accessed as a normal browser versus as **Googlebot**.

This tool helps detect potential **User-Agent based content differences**, such as cloaking or bot-specific access control mechanisms.

Designed for lab/educational use only — **do not** run this against systems you don’t own or have explicit permission to test.

## Features

* Sends HTTP requests using two different User-Agents:

  * Googlebot
  * Chrome browser
* Compares full HTML responses.
* Displays HTTP status codes for both requests.
* Outputs a unified diff highlighting content differences.
* Single-file script.
* Minimal dependencies (`requests`).

## How to Run

1. Install dependency:

```bash
pip install requests
```

2. Run the script:

```bash
python3 Googlebot.py <URL>

# Example:
python3 Googlebot.py https://example.com
```

3. The script will:

   * Send one request as Googlebot.
   * Send one request as a Chrome browser.
   * Compare responses.
   * Display differences if found.

---

## What This Detects

This tool can help identify:

* Content cloaking (different content served to search engines)
* Bot-specific bypass behavior
* Basic WAF filtering differences
* Hidden SEO manipulation
* Access control misconfigurations

---

## Notes

* This script performs a simple raw HTML comparison.
* Dynamic content (timestamps, CSRF tokens, session IDs) may cause false positives.
* Some websites block fake Googlebot user-agents using reverse DNS validation.
* Only basic HTTP GET requests are supported.
* No JavaScript rendering is performed.

---

## Ethics & Legality

Only run this against systems you own or have explicit written permission to test.

Testing websites without authorization may be illegal and unethical.

Use this tool only for:

* Learning
* CTF challenges
