# Phishing Link Safety Checker

## Description
Phishing Link Safety Checker is a Python-based security tool that analyzes URLs and identifies potential phishing threats.

The program scans links for suspicious patterns, insecure connections, and phishing-related keywords to help users identify potentially dangerous websites.

## Features
- URL analysis for phishing indicators
- Detection of suspicious keywords
- HTTPS security validation
- Identification of unusual patterns in links

## Technologies Used
- Python
- Regular Expressions

## Project Structure
phishing-link-safety-checker
│
├── phishing_checker.py
└── README.md

## How to Run

1. Run the script
python phishing_checker.py

2. Enter a URL to analyze

The program will display potential security warnings if suspicious patterns are detected.

## Example

Input:
http://secure-login-bank123.com

Output:
HTTPS Check: WARNING - Link is not secure  
Suspicious Keywords Found: login, secure, bank  
Warning: URL contains unusual number patterns

## Author
Venigalla Navya Sai
