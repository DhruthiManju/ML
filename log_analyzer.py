
from collections import Counter
from datetime import datetime
from pathlib import Path


# Step 1: Define log file location
LOG_FILE = Path("access.log")


# Step 2: Main analyzer function
def analyze_logs():

    total_requests = 0
    successful_requests = 0
    failed_requests = 0

    status_counts = Counter()
    endpoint_errors = Counter()
    error_types = Counter()
    hourly_errors = Counter()

    malformed_lines = 0

    try:

        # Step 3: Read the file line by line
        with LOG_FILE.open("r", encoding="utf-8") as file:

            for line in file:

                # Step 4: Split each log record
                parts = line.strip().split("|")

                if len(parts) != 5:
                    malformed_lines += 1
                    continue

                timestamp = parts[0].strip()
                status_code = parts[1].strip()
                endpoint = parts[2].strip()
                client_ip = parts[3].strip()
                error_message = parts[4].strip()

                # Step 5: Validate data
                try:
                    status_code = int(status_code)

                    log_time = datetime.strptime(
                        timestamp, "%Y-%m-%d %H:%M:%S"
                    )

                except ValueError:
                    malformed_lines += 1
                    continue

                # Step 6: Count total requests
                total_requests += 1
                status_counts[status_code] += 1

                # Step 7: Identify failed requests
                if status_code >= 400:

                    failed_requests += 1

                    endpoint_errors[endpoint] += 1
                    error_types[error_message] += 1

                    hour = log_time.strftime("%Y-%m-%d %H:00")
                    hourly_errors[hour] += 1

                else:
                    successful_requests += 1

        # Step 8: Display general statistics
        print("\n========== LOG ANALYSIS REPORT ==========")

        print("Total Requests:", total_requests)
        print("Successful Requests:", successful_requests)
        print("Failed Requests:", failed_requests)
        print("Malformed Lines:", malformed_lines)

        # Step 9: Status code frequency
        print("\n--- Status Code Frequency ---")

        for code, count in status_counts.most_common():
            print(f"Status {code}: {count} requests")

        # Step 10: Top failing endpoints
        print("\n--- Top Failing Endpoints ---")

        for endpoint, count in endpoint_errors.most_common(5):
            print(f"{endpoint}: {count} failures")

        # Step 11: Error type frequency
        print("\n--- Error Type Frequency ---")

        for error, count in error_types.most_common():
            print(f"{error}: {count} occurrences")

        # Step 12: Hourly error analysis
        print("\n--- Hourly Error Analysis ---")

        for hour, count in sorted(hourly_errors.items()):
            print(f"{hour}: {count} errors")

        peak_hour = None
        peak_count = 0

        if hourly_errors:
            peak_hour, peak_count = hourly_errors.most_common(1)[0]

            print("\nPeak Error Hour:", peak_hour)
            print("Errors During Peak Hour:", peak_count)

        # Step 13: Incident summary
        print("\n========== INCIDENT SUMMARY ==========")

        if failed_requests > 0:

            print(
                f"{failed_requests} failures detected "
                f"out of {total_requests} requests."
            )

            if endpoint_errors:
                top_endpoint, top_count = (
                    endpoint_errors.most_common(1)[0]
                )

                print(
                    f"Most affected endpoint: "
                    f"{top_endpoint} ({top_count} failures)."
                )

            if error_types:
                top_error, error_count = (
                    error_types.most_common(1)[0]
                )

                print(
                    f"Most common error: "
                    f"{top_error} ({error_count} occurrences)."
                )

            if hourly_errors:
                print(
                    f"Highest error activity: "
                    f"{peak_hour} ({peak_count} errors)."
                )

        else:
            print("No failed requests detected.")

        print("\n========== ANALYSIS COMPLETED ==========")

    except FileNotFoundError:
        print("Error: Log file not found!")
        print("Please check the logs/access.log path.")


# Step 14: Execute the program
if __name__ == "__main__":
    analyze_logs()
