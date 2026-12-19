# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 1
# Question Number: 1.2
# Text Forensics & Password Policy Auditor

import re

paragraph = input("Enter a paragraph: ")
password = input("Enter a candidate password: ")

words = re.findall(r"\b[\w']+\b", paragraph)
sentences = [s for s in re.split(r"[.!?]+", paragraph) if s.strip()]

uppercase = sum(ch.isupper() for ch in paragraph)
lowercase = sum(ch.islower() for ch in paragraph)
digits = sum(ch.isdigit() for ch in paragraph)
spaces = sum(ch.isspace() for ch in paragraph)
special = sum(not ch.isalnum() and not ch.isspace() for ch in paragraph)

print("\n--- TEXT FORENSICS REPORT ---")
print("Word count:", len(words))
print("Sentence count:", len(sentences))
print("Uppercase letters:", uppercase)
print("Lowercase letters:", lowercase)
print("Digits:", digits)
print("Special symbols:", special)
print("Spaces:", spaces)

palindrome_words = [w for w in words if len(w) > 1 and w.lower() == w[::-1].lower()]
print("Palindrome words:", palindrome_words if palindrome_words else "None")
print("Reversed words:", [w[::-1] for w in words])

# Mask email addresses and phone-like digit sequences in the paragraph.
masked = re.sub(r"[\w.-]+@[\w.-]+\.\w+", "[EMAIL MASKED]", paragraph)
masked = re.sub(r"\b\d{10}\b", "[PHONE MASKED]", masked)
print("Masked preview:", masked)

rules = {
    "At least 10 characters": len(password) >= 10,
    "Contains uppercase and lowercase": any(c.isupper() for c in password) and any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a symbol": any(not c.isalnum() and not c.isspace() for c in password),
    "Contains no spaces": not any(c.isspace() for c in password)
}

print("\n--- PASSWORD AUDIT ---")
score = 0
for rule, passed in rules.items():
    print(("PASS" if passed else "FAIL") + " - " + rule)
    score += int(passed)

print(f"Password strength: {score}/5")
