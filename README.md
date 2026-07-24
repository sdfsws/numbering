# Numbering - Voucher Image Archiver

This repository contains a portable export package for a Microsoft Power Automate Desktop (PAD) project that processes voucher images.

## What the project does

The workflow is designed to:

1. Let the operator choose a folder that contains voucher images.
2. Extract a voucher number from the filename, barcode/QR, OCR, or manual review.
3. Validate the voucher number against a configured range.
4. Rename the archived copy using the normalized voucher number.
5. Copy processed images into a structured archive folder.
6. Detect duplicate images and duplicate voucher numbers.
7. Queue failed OCR cases for manual matching.
8. Store processing state in SQLite so interrupted runs can resume.
9. Produce logs and summary reports.

## Repository structure

```text
.
├── config/
│   └── settings.example.json      # Runtime settings template used by PAD and helper scripts
├── database/
│   └── schema.sql                 # SQLite schema for images, vouchers, logs, errors, and resume history
├── pad/
│   ├── README.md                  # Notes about the PAD export package
│   ├── manifest.json              # PAD flow metadata and dependencies
│   ├── variables.json             # PAD variable inventory
│   └── flows/
│       └── VoucherImageArchiver.flow.md
│                                      # Textual PAD flow/subflow export for review and reconstruction
└── scripts/
    ├── init_database.py           # Creates the SQLite database from the schema
    ├── ocr_extract.py             # Helper entry point for voucher-number extraction
    └── run_ocr.ps1                # PowerShell wrapper callable from PAD
```

## Quick start

1. Install Python 3.10 or later.
2. Copy `config/settings.example.json` to a local settings file and set `source_folder` and `archive_folder`.
3. Initialize the database:

   ```bash
   python scripts/init_database.py --db data/vouchers.sqlite3 --schema database/schema.sql
   ```

4. In Power Automate Desktop, create or import the flow described in `pad/flows/VoucherImageArchiver.flow.md`.
5. Configure PAD actions to call `scripts/run_ocr.ps1` for voucher-number extraction.
6. Run the PAD flow and review generated logs, reports, and manual-review items.

## Helper script example

```bash
python scripts/ocr_extract.py ./samples/Voucher_000123.jpg --zero-padding 6
```

The script returns JSON that PAD can parse, including `voucher_number`, `source`, `confidence`, `detected_text`, and `error`.

## Next step

After the real PAD export files and any production helper scripts are added, request the full engineering analysis so the flows, logic, errors, and redesign can be reviewed against the actual implementation.
