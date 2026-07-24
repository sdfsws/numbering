# Power Automate Desktop Project Export

This folder contains the repository-friendly export package for the voucher numbering Power Automate Desktop solution.

## Contents

- `flows/VoucherImageArchiver.flow.md`: Textual flow export that mirrors the PAD implementation and can be used to rebuild or review the desktop flow.
- `manifest.json`: Flow metadata, inputs, subflows, and dependencies.
- `variables.json`: Shared PAD variables and expected data types.

> Note: Power Automate Desktop proprietary exports may include environment-specific identifiers. This package stores the portable logic, helper scripts, configuration, and schema needed for review and reconstruction.
