# report_generator.py
# This program generates a password security audit report

report_content = """
PASSWORD SECURITY AUDIT REPORT
------------------------------
Project Name: Password Cracking & Credential Attack Suite

Summary:
Weak password practices were identified during testing using
dictionary-based and brute-force simulation techniques.

Attack Techniques Simulated:
- Dictionary Attack
- Brute-Force Attack (Simulation)

Risk Level:
HIGH

Recommendations:
1. Use passwords with a minimum of 12 characters
2. Avoid using names, birth years, or common words
3. Use a combination of uppercase, lowercase, numbers, and symbols
4. Enable account lockout after multiple failed attempts
5. Implement multi-factor authentication (MFA)
"""

# Write report to a file
with open("final_report.txt", "w") as file:
    file.write(report_content)

print("[+] Password audit report generated successfully!")
print("[+] Saved as final_report.txt")

