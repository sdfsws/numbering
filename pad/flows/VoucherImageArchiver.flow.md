# Voucher Image Archiver - PAD Flow Export

## Main flow

1. Run subflow `Initialize`.
2. Run subflow `Load Settings`.
3. Display folder selection dialog for the source image folder when `Settings.source_folder` is empty.
4. Display folder selection dialog for the archive folder when `Settings.archive_folder` is empty.
5. Run subflow `Search Images`.
6. For each image in `ImageQueue`:
   1. Run subflow `Process Image`.
   2. Commit processing state to SQLite after each image.
7. Run subflow `Generate Report`.
8. Run subflow `Cleanup`.

## Subflows

### Initialize

- Create required runtime folders: `logs`, `reports`, `manual_review`, and `archive`.
- Initialize counters: `TotalImages`, `ProcessedImages`, `SuccessCount`, `ErrorCount`, `ManualReviewCount`, and `DuplicateCount`.
- Open or create the SQLite database using `database/schema.sql`.

### Load Settings

- Read `config/settings.example.json` or the user-selected settings file.
- Validate number range, archive path, source path, supported extensions, OCR strategy, and duplicate policy.
- Stop execution with a clear message when mandatory settings are missing.

### Search Images

- Enumerate supported extensions recursively when `recursive_search` is enabled.
- Exclude already processed images by checking `processing_history` and file hash.
- Sort files by name for deterministic processing.

### Process Image

1. Calculate file hash.
2. Check duplicate image hash and duplicate voucher number.
3. Try extracting the voucher number in this order:
   1. Filename regular expression.
   2. Barcode or QR helper script.
   3. OCR helper script.
   4. Manual review queue.
4. Validate the extracted number against configured range and padding length.
5. Build the archive destination path by voucher type and voucher number.
6. Copy the original image to the archive.
7. Rename the copied file using the normalized voucher number.
8. Record success, duplicate, manual, or error status in SQLite.

### Manual Review

- Move unresolved images into `manual_review` without deleting originals.
- Create a CSV row containing image path, detected text, error reason, and suggested number.
- Allow a later run to resume after a user fills `manual_review/manual_review.csv`.

### Generate Report

- Export CSV report with totals, failures, duplicates, manual items, OCR count, elapsed time, and average time per image.
- Store the report path in `processing_history`.

### Cleanup

- Close database connections.
- Flush log files.
- Release image-processing temporary files.
