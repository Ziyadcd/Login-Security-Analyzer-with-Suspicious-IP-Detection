================= SECURITY LOG ANALYZER - README =================

Project: Security Log Analyzer
Author: Ziyad Mouzoun
Date: 2025-08-29

Description:
-------------
This Python-based Security Log Analyzer reads login logs, identifies suspicious IPs, 
and detects possible targeted accounts. It generates a structured text report 
highlighting failed login attempts and potential brute-force attacks.  

This project was **tested on a real website** owned by the author to verify functionality.

Key Features:
-------------
1. General statistics:
   - Total successful logins
   - Total failed logins
   - Number of unique IPs

2. Suspicious IP detection:
   - Flags IPs with more than 5 failed login attempts
   - Marks suspected brute-force attacks

3. Per-user login summary:
   - Displays total failed attempts per user
   - Lists all IPs involved in failed attempts

4. Report generation:
   - Creates a readable report in text format
   - Highlights top suspicious IPs and possible targeted accounts

Usage:
------
1. Place your login log file in the designated folder.
2. Ensure Python is installed and accessible via `py`.
3. Run the Python scripts manually:
   - `Porce.py` : analyzes login logs
   - `Rapport.py` : generates the report `rapport.txt`
4. Review `rapport.txt` for the results.

Example Report:
---------------
================= SECURITY LOG ANALYZER REPORT =================

Report generated: 2025-08-29 22:47:22

[1] General Statistics
-------------------------------------------------
Total Success :0
Total Failed :12
Total Sign in :12
Number of Ips Unique :3
-----------------------------------------------------------------
[ TOP SUSPICIOUS IP ] 
192.168.10.5 Failed 7 Times

--------------------------------------------
[ Possible Targeted Account] 
Admine Possible targeted by brute-force due to multiple failed attempts from different IPs

[2] Suspicious IPs (More than 5 fails in same moment)
-------------------------------------------------
-IP : 192.168.10.5 :
   Failed Attempts: 7
   Last Attempt : 2025-08-29 21:30:12
   Status: SUSPECTED BRUTE FORCE

-IP : 10.0.0.12 :
   Failed Attempts: 6
   Last Attempt : 2025-08-29 21:35:07
   Status: SUSPECTED BRUTE FORCE

[3] Per-User Login Summary
-------------------------------------------------
-User : Admine
Total failed :8
Ip involved : 192.168.10.5, 10.0.0.12,

-User : QQQQ
Total failed :4
Ip involved : 192.168.10.5, 10.0.0.12,

END OF RAPPORT

Notes:
------
- Scripts are designed to be run manually; no automation is included.
- All IPs in reports are **fake examples** for demonstration.
- Suspicious IP threshold can be adjusted in the scripts.
- This analyzer was **tested on a real website owned by Ziyad Mouzoun**.
