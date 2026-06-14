# Official Documents Workflow & Archive System

![Project Banner](docs/screenshots/00_project_banner.png)

## Overview

**Official Documents Workflow & Archive System** is a digital administrative system designed to make the circulation of official documents between university/organization departments faster, easier, and more organized.

The idea of the project is simple but practical: instead of sending a person from one department to another to collect a paper copy of an official book, reply, or circular, the document can be received digitally, printed when needed, and archived directly inside the system.

This public repository is a **cleaned GitHub portfolio version** prepared by **Hassan Abdulsalam Mohammed**. It removes all private university identity, real database credentials, compiled deployment files, and sensitive configuration data.

---

## Author

**Hassan Abdulsalam Mohammed**

This portfolio-ready version was cleaned, documented, analyzed, and prepared for GitHub by **Hassan Abdulsalam Mohammed**.

© 2026 Hassan Abdulsalam Mohammed. Documentation, screenshots, demo code, cleanup, and public portfolio preparation.

---

## What Problem Does It Solve?

In many academic or administrative environments, official documents are still exchanged manually. For example:

- Administration sends a circular to departments.
- A department sends an official answer to another department.
- Someone must physically go, receive a copy, return to the department, print it, and archive it.
- Tracking becomes difficult when many documents move between departments.

This system reduces that workflow by allowing departments to **send, receive, print, and archive official documents digitally**.

---

## Main Features

- Role-based access for admin and department users
- Send official documents between departments
- Receive incoming official books and replies
- Attach and manage PDF files
- Print received documents when a physical copy is needed
- Archive documents digitally
- Search documents by number, title, department, date, or status
- Track document status: sent, received, printed, archived
- Manage departments and authorized users
- Maintain an audit trail for document actions
- Reduce manual paper movement between departments

---

## Screenshots

### Secure Login & Dashboard
![Secure Login Dashboard](docs/screenshots/01_secure_login_dashboard.png)

### Incoming Official Documents Inbox
![Incoming Documents Inbox](docs/screenshots/02_incoming_documents_inbox.png)

### Sending Documents Between Departments
![Send Document](docs/screenshots/03_send_document_to_departments.png)

### Receive, Print, and Archive Workflow
![Receive Print Archive Workflow](docs/screenshots/04_receive_print_archive_workflow.png)

### Searchable Digital Archive
![Searchable Archive](docs/screenshots/05_searchable_digital_archive.png)

### Departments and Permissions
![Departments and Permissions](docs/screenshots/06_departments_and_permissions.png)

### Status Monitoring and Reports
![Status Reports](docs/screenshots/07_status_monitoring_reports.png)

### Database and Workflow Model
![Database Model](docs/screenshots/08_database_workflow_model.png)

---

## Technology Context

The uploaded original package was a **Windows ClickOnce deployment** for a desktop administrative document system. It included compiled files and third-party deployment dependencies, but it did not include full source code.

For GitHub safety, this repository does **not** publish compiled deployment files such as `.exe`, `.dll`, `.pdb`, `.config`, `.application`, or `.manifest`.

Instead, this repository includes:

- Clean project documentation
- Portfolio screenshots
- Sanitized database schema
- Safe demo seed data
- A small Flask demo that represents the workflow logic
- Security and sanitization reports

---

## Demo Application

A small safe demo application is included under `src/app.py` to demonstrate the core workflow concept.

### Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/app.py
```

Then open:

```text
http://127.0.0.1:5000
```

---

## Suggested Real Production Architecture

For a real organization, this type of system can be implemented with:

- ASP.NET Core or .NET Desktop/WinForms/WPF
- SQL Server or MySQL
- Secure file storage for PDF documents
- Role-based access control
- Password hashing and authentication
- Audit logging
- Backup strategy
- Document retention rules
- HTTPS and secure deployment

---

## Repository Structure

```text
official-documents-management-system/
├── README.md
├── AUTHOR.md
├── LICENSE.md
├── NOTICE.md
├── SECURITY.md
├── requirements.txt
├── src/
│   └── app.py
├── database/
│   ├── schema_sanitized.sql
│   └── demo_seed_data.sql
├── docs/
│   ├── PROJECT_ANALYSIS.md
│   ├── INTERFACE_EXPLANATIONS.md
│   ├── SANITIZATION_REPORT.md
│   └── screenshots/
└── assets/
    └── images/
```

---

## Important Security Note

The original uploaded package contained sensitive deployment configuration. Those files were removed from this public version.

Never publish production database credentials, private server paths, compiled deployment packages, or organization-specific identities to a public GitHub repository.

---

## License

This public demo and documentation are released under the MIT License.

