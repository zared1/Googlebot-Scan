import sys
import requests
import difflib

def fetch_url(url, user_agent):
    headers = {"User-Agent": user_agent}
    try:
        response = requests.get(url, headers=headers, timeout=10)
        return response.status_code, response.text
    except requests.exceptions.RequestException as e:
        print(f"[!] Request failed for UA '{user_agent}': {e}")
        return None, None

def main():
    if len(sys.argv) != 2:
        print(f"Usage: python3 {sys.argv[0]} <URL>")
        sys.exit(1)

    url = sys.argv[1]

  
    googlebot_ua = "Googlebot/2.1 (+http://www.google.com/bot.html)"
    chrome_ua = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

    print("[*] Sending request as Googlebot...")
    google_status, google_html = fetch_url(url, googlebot_ua)

    print("[*] Sending request as Chrome browser...")
    chrome_status, chrome_html = fetch_url(url, chrome_ua)

    if google_html is None or chrome_html is None:
        print("[!] One of the requests failed. Exiting.")
        sys.exit(1)

    print(f"\n[+] Googlebot Status Code: {google_status}")
    print(f"[+] Chrome Status Code: {chrome_status}")

    if chrome_html != google_html:
        print("\n[!] Differences detected between responses:\n")
        diff = difflib.unified_diff(
            chrome_html.splitlines(),
            google_html.splitlines(),
            fromfile="Chrome",
            tofile="Googlebot",
            lineterm=""
        )
        for line in diff:
            print(line)
    else:
        print("\n[+] No differences found. Content appears identical.")

if __name__ == "__main__":
    main()
