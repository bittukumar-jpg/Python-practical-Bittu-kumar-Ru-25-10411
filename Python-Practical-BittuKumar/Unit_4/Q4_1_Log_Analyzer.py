# Name: Bittu Kumar
# ERP: Ru=25-10411
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime

log_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login completed",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 INFO Request processed successfully",
    "2026-12-01 09:20:00 ERROR Database connection failed",
    "2026-12-01 09:25:00 INFO Retry connection started",
    "2026-12-01 09:30:00 INFO Database connection restored",
    "2026-12-01 09:35:00 WARNING Disk space is low",
    "2026-12-01 09:40:00 INFO Backup started",
    "2026-12-01 09:45:00 INFO Backup completed",
    "2026-12-01 09:50:00 ERROR File permission denied",
    "2026-12-01 09:55:00 INFO User logout completed",
    "2026-12-01 10:00:00 INFO Server health check passed",
    "2026-12-01 10:05:00 WARNING CPU usage is high",
    "2026-12-01 10:10:00 INFO Request processed successfully",
    "2026-12-01 10:15:00 INFO Cache cleared",
    "2026-12-01 10:20:00 ERROR Service timeout occurred",
    "2026-12-01 10:25:00 INFO Service restarted",
    "2026-12-01 10:30:00 INFO Server health check passed",
    "2026-12-01 10:35:00 WARNING Unusual traffic detected"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(log_lines) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    content = file.read()

lines = content.splitlines()
severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
word_counter = Counter()

for line in lines:
    parts = line.split()
    if len(parts) >= 3 and parts[2] in severity_counts:
        severity_counts[parts[2]] += 1
    word_counter.update(word.lower().strip(".,:;!?") for word in parts[3:])

report = [
    "SERVER LOG ANALYSIS REPORT",
    "==========================",
    f"Total lines: {len(lines)}",
    f"Total words: {len(content.split())}",
    f"Total characters: {len(content)}",
    f"INFO entries: {severity_counts['INFO']}",
    f"WARNING entries: {severity_counts['WARNING']}",
    f"ERROR entries: {severity_counts['ERROR']}",
    "",
    "Top 5 frequent message words:"
]
for word, count in word_counter.most_common(5):
    report.append(f"{word}: {count}")

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("\nCreated server.log, report.txt and updated audit.txt.")
