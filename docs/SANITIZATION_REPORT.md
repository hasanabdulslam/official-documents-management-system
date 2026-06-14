# Sanitization Report

## Original Upload Inspection

The uploaded package was a Windows ClickOnce deployment package. It included compiled application files and deployment dependencies rather than full source code.

## Removed / Excluded from GitHub

- `.exe` deployment files
- `.dll` third-party binaries
- `.pdb` debug files
- `.config` files
- `.application` files
- `.manifest` files
- `.deploy` files
- Organization-specific names and logos
- Production database connection strings
- Private build/publisher identity information

## Why These Were Removed

These files can expose:

- Database server information
- Usernames and passwords
- Local machine paths
- Organization identity
- Third-party proprietary binaries
- Internal deployment metadata

## Public Replacement

The public GitHub version contains safe documentation, screenshots, sanitized schema, demo data, and a small demo app that explains the workflow without exposing sensitive data.
