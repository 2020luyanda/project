# Lab 02: SSH Brute-Force Detector (Python + Git)

**Scenario:** You're a SOC analyst. A company's web server was attacked overnight.
They hand you its SSH login log, `auth.log`, and ask: *"Who attacked us, and did anyone get in?"*

This is real work: SOC analysts do this every day, and it's a great first portfolio project.

## What the log looks like
```
Nov 28 08:00:36 webserver sshd[6741]: Failed password for admin from 185.220.101.4 port 40217 ssh2
Nov 28 08:00:43 webserver sshd[1350]: Accepted password for sipho from 10.0.0.12 port 30933 ssh2
Nov 28 08:00:56 webserver sshd[3281]: Failed password for invalid user git from 103.99.0.122 port 51234 ssh2
```
- `Failed password`: someone tried a wrong password
- `Accepted password`: someone logged in successfully
- Some lines are noise (CRON). Your code must ignore them.

## Your task: write `detector.py`

Do the levels in order. Each one builds on the last.

### Level 1: Read the file
- [ ] Open `auth.log` and print how many lines it has.

### Level 2: Count failures
- [ ] Count the total number of `Failed password` lines.
- [ ] Count the total number of `Accepted password` lines.

### Level 3: Who is attacking?
- [ ] For each IP address, count how many failed logins it had (hint: a `dict`).
- [ ] Print the IPs sorted from most to fewest failures.

### Level 4: Raise the alarm
- [ ] Any IP with **10 or more** failures is a brute-force attacker. Print `ALERT: <ip> - <n> failed attempts`.
- [ ] Which **usernames** did attackers try most? Print the top 3.

### Level 5: The question that matters
- [ ] Did any **attacker IP** (from Level 4) ever get an `Accepted password`?
      If yes, print `CRITICAL: <user> logged in from attacker IP <ip>`. This means the server was breached.

### Level 6 (bonus)
- [ ] Take the file name as an argument: `python detector.py auth.log`
- [ ] Make the threshold an option: `python detector.py auth.log --threshold 5` (look up `argparse`)

## Rules
1. **Don't ask AI to write it for you.** Ask for hints only. This is how you prove you know Python.
2. Python tools you'll need: `open()`, `for` loops, `if ... in line`, `.split()`, `dict`, `sorted()`.
3. Check your results:
   - Total failed logins: **106**
   - Top attacker has **60** failures
   - There are **3** attacker IPs
   - Level 5 finds **1** critical breach

## When you're done: commit it to GitHub
```bash
cd ~/project
git pull
git add ml-security-roadmap/labs/02_log_analyzer/detector.py
git commit -m "Add SSH brute-force detector"
git push
```
