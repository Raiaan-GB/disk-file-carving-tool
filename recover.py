import os
import re
import datetime

SIGNATURES = {
    "jpg": {
        "header": b"\xFF\xD8",
        "footer": b"\xFF\xD9"
    },
    "png": {
        "header": b"\x89PNG\r\n\x1a\n",
        "footer": b"IEND\xae\x42\x60\x82"
    },
    "pdf": {
        "header": b"%PDF",
        "footer": b"%%EOF"
    }
}

def log(message):
    """Append a timestamped message to forensic_log.txt and print it."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}\n"

    with open("forensic_log.txt", "a", encoding="utf-8") as log_file:
        log_file.write(line)

    print(message)

def recover_files(image_path):
    if not os.path.exists("recovered"):
        os.makedirs("recovered")

    log(f"Starting recovery on: {image_path}")

    try:
        with open(image_path, "rb") as f:
            data = f.read()
        log(f"Loaded {len(data)} bytes from image")
    except Exception as e:
        log(f"ERROR: Could not read image file: {e}")
        return

    for ftype, sig in SIGNATURES.items():
        header = sig["header"]
        footer = sig["footer"]

        log(f"\nScanning for {ftype.upper()} files...")

        start_positions = [m.start() for m in re.finditer(re.escape(header), data)]
        end_positions = [m.end() for m in re.finditer(re.escape(footer), data)]

        log(f"Found {len(start_positions)} headers and {len(end_positions)} footers")

        recovered_count = 0
        for start in start_positions:
            end = next((e for e in end_positions if e > start), None)

            if end:
                recovered_data = data[start:end]
                filename = f"recovered/{ftype}_{start}_{end}.{ftype}"

                try:
                    with open(filename, "wb") as out:
                        out.write(recovered_data)

                    log(f"Recovered {filename} (bytes {start} to {end}, size: {len(recovered_data)} bytes)")
                    recovered_count += 1
                except Exception as e:
                    log(f"ERROR: Could not write {filename}: {e}")

        log(f"Recovered {recovered_count} {ftype.upper()} file(s)")

    log("\nRecovery complete.\n")
    print("\nAll files recovered. Check the 'recovered' folder.")

if __name__ == "__main__":
    print("=== File Carving & Recovery Tool ===")
    print()
    image_path = input("Enter path to disk image (e.g., disk.img): ").strip()

    if not os.path.isfile(image_path):
        print(f"Error: File '{image_path}' does not exist.")
    else:
        recover_files(image_path)

