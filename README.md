# Disk File-Carving Tool

A Python file-carving/recovery tool for digital forensics coursework: scans a raw disk image byte-by-byte for known file signatures (JPG, PNG, PDF) and recovers each match into a separate file, with a timestamped forensic log of every step.

## How it works

For each supported file type, the tool searches the image for its header and footer byte signatures (e.g. `\xFF\xD8`...`\xFF\xD9` for JPEG), extracts everything between the first header and the next footer that follows it, and writes the recovered bytes out under `recovered/`. Every action — bytes loaded, signatures found, files recovered, errors — is appended to `forensic_log.txt` with a timestamp, matching the kind of audit trail expected in a forensic workflow.

Supported signatures: **JPG**, **PNG**, **PDF**.

## Usage

```bash
python recover.py
```

You'll be prompted for a path to a disk image (a sample `disk.img` is included). Recovered files are written to `recovered/`, and each run appends to `forensic_log.txt`.
