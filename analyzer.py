from collections import Counter

def analyze_logs(lines):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    error_messages = []

    for line in lines:
        if "INFO" in line:
            counts["INFO"] += 1
        elif "WARNING" in line:
            counts["WARNING"] += 1
        elif "ERROR" in line:
            counts["ERROR"] += 1
            error_messages.append(line.split("ERROR", 1)[1].strip())

    most_common_error = None
    if error_messages:
        most_common_error = Counter(error_messages).most_common(1)[0]

    return counts, most_common_error

def read_logs(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return file.readlines()

def write_report(counts, most_common_error):
    with open("C:\Python Projects\Week 18 - Log File Analyzer/report.txt", "w", encoding="utf-8") as file:
        file.write("LOG ANALYSIS REPORT\n")
        file.write("===================\n\n")
        file.write(f"INFO: {counts['INFO']}\n")
        file.write(f"WARNING: {counts['WARNING']}\n")
        file.write(f"ERROR: {counts['ERROR']}\n\n")

        if most_common_error:
            msg, count = most_common_error
            file.write(f"Most common error ({count} times):\n")
            file.write(msg + "\n")
        else:
            file.write("No errors found.\n")

def main():
    try:
        lines = read_logs("C:\Python Projects\Week 18 - Log File Analyzer/app.log")
        counts, common_error = analyze_logs(lines)
        write_report(counts, common_error)
        print("Log analysis complete. Report saved to report.txt")
    except FileNotFoundError:
        print("Log file not found.")

if __name__ == "__main__":
    main()