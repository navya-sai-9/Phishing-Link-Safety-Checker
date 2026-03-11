import re

# suspicious keywords often used in phishing links
suspicious_keywords = [
    "login",
    "verify",
    "update",
    "secure",
    "account",
    "bank",
    "password"
]

url = input("Enter a URL to analyze: ")

print("\nAnalyzing link...\n")

# Check HTTPS
if url.startswith("https://"):
    print("HTTPS Check: Secure connection detected")
else:
    print("HTTPS Check: WARNING - Link is not secure")

# Check suspicious keywords
found_keywords = [word for word in suspicious_keywords if word in url.lower()]

if found_keywords:
    print("Suspicious Keywords Found:", ", ".join(found_keywords))
else:
    print("No suspicious keywords detected")

# Check if URL looks strange
if re.search(r"\d{2,}", url):
    print("Warning: URL contains unusual number patterns")

print("\nAnalysis Complete")