import subprocess

hostname = input("Enter domain name: ")

print("\nPerforming DNS Lookup...")
print("--------------------------------")

try:
    result = subprocess.run(
        ["nslookup", hostname],
        capture_output=True,
        text=True,
        timeout=10
    )

    if result.returncode == 0:
        print("DNS Lookup Results:\n")
        print(result.stdout)

        if "Address" in result.stdout:
            print("DNS lookup completed.")
        else:
            print("No DNS information found.")
    else:
        print("DNS lookup failed.")
        print(result.stderr)

except subprocess.TimeoutExpired:
    print("Error: DNS lookup timed out.")

except FileNotFoundError:
    print("Error: nslookup command is not available.")

print("--------------------------------")
print("Program execution completed.")
