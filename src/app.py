"""
Official Documents Workflow & Archive System - Portfolio Demo
Author: Hassan Abdulsalam Mohammed

This is a safe public demo inspired by a real administrative document workflow.
It does not include private university data, production credentials, proprietary DLLs,
or any compiled deployment files from the original internal project.
"""

from __future__ import annotations
from dataclasses import dataclass, field
from datetime import datetime, date
from enum import Enum
from typing import Dict, List
from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

class DocumentStatus(str, Enum):
    SENT = "Sent"
    RECEIVED = "Received"
    PRINTED = "Printed"
    ARCHIVED = "Archived"

@dataclass
class Department:
    id: int
    name: str

@dataclass
class DocumentRecipient:
    department_id: int
    status: DocumentStatus = DocumentStatus.SENT
    received_at: str | None = None
    printed_at: str | None = None
    archived_at: str | None = None

@dataclass
class OfficialDocument:
    id: int
    document_number: str
    title: str
    sender_department_id: int
    book_date: str
    file_name: str
    recipients: List[DocumentRecipient] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M"))

DEPARTMENTS: Dict[int, Department] = {
    1: Department(1, "Administration"),
    2: Department(2, "Registration"),
    3: Department(3, "Finance"),
    4: Department(4, "Academic Affairs"),
    5: Department(5, "IT Unit"),
}

DOCUMENTS: Dict[int, OfficialDocument] = {
    1: OfficialDocument(
        id=1,
        document_number="D-2024-091",
        title="Administrative Circular",
        sender_department_id=1,
        book_date="2024-09-11",
        file_name="administrative_circular.pdf",
        recipients=[DocumentRecipient(2, DocumentStatus.RECEIVED), DocumentRecipient(3, DocumentStatus.PRINTED)]
    ),
    2: OfficialDocument(
        id=2,
        document_number="D-2024-092",
        title="Reply to Department Request",
        sender_department_id=2,
        book_date="2024-09-11",
        file_name="reply_letter.pdf",
        recipients=[DocumentRecipient(1, DocumentStatus.ARCHIVED), DocumentRecipient(4, DocumentStatus.SENT)]
    ),
}

HTML = """
<!doctype html>
<html>
<head>
    <title>Official Documents Workflow</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; background: #f8fafc; color: #1f2937; }
        header { background: #1f2937; color: white; padding: 24px 42px; }
        main { padding: 30px 42px; }
        .grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 22px; }
        .card { background: white; border: 1px solid #e2e8f0; border-radius: 16px; padding: 18px; }
        table { width: 100%; border-collapse: collapse; background: white; border-radius: 14px; overflow: hidden; }
        th, td { padding: 13px 14px; border-bottom: 1px solid #e2e8f0; text-align: left; font-size: 14px; }
        th { background: #f1f5f9; color: #475569; }
        a, button { background: #2563eb; color: white; border: 0; padding: 9px 12px; border-radius: 8px; text-decoration: none; cursor: pointer; }
        input, select { padding: 10px; border: 1px solid #cbd5e1; border-radius: 8px; margin: 4px; }
        form { margin: 0; }
        .muted { color: #64748b; }
    </style>
</head>
<body>
<header>
    <h1>Official Documents Workflow & Archive System</h1>
    <p>Safe public portfolio demo by Hassan Abdulsalam Mohammed</p>
</header>
<main>
    <div class="grid">
        <div class="card"><b>{{ total }}</b><br><span class="muted">Total Documents</span></div>
        <div class="card"><b>{{ sent }}</b><br><span class="muted">Sent Records</span></div>
        <div class="card"><b>{{ printed }}</b><br><span class="muted">Printed Records</span></div>
        <div class="card"><b>{{ archived }}</b><br><span class="muted">Archived Records</span></div>
    </div>

    <div class="card">
        <h2>Send New Official Document</h2>
        <form method="post" action="/send">
            <input name="document_number" placeholder="Document number" required>
            <input name="title" placeholder="Document title" required>
            <input name="file_name" placeholder="PDF file name" required>
            <select name="sender_department_id">
                {% for d in departments.values() %}<option value="{{ d.id }}">{{ d.name }}</option>{% endfor %}
            </select>
            <select name="recipient_department_id">
                {% for d in departments.values() %}<option value="{{ d.id }}">{{ d.name }}</option>{% endfor %}
            </select>
            <button type="submit">Send</button>
        </form>
    </div>

    <h2>Document Archive</h2>
    <table>
        <tr>
            <th>No.</th><th>Title</th><th>Sender</th><th>Recipients / Status</th><th>Book Date</th><th>File</th>
        </tr>
        {% for doc in documents.values() %}
        <tr>
            <td>{{ doc.document_number }}</td>
            <td>{{ doc.title }}</td>
            <td>{{ departments[doc.sender_department_id].name }}</td>
            <td>
            {% for r in doc.recipients %}
                {{ departments[r.department_id].name }}: <b>{{ r.status.value }}</b><br>
            {% endfor %}
            </td>
            <td>{{ doc.book_date }}</td>
            <td>{{ doc.file_name }}</td>
        </tr>
        {% endfor %}
    </table>
</main>
</body>
</html>
"""

def stats():
    statuses = [r.status for doc in DOCUMENTS.values() for r in doc.recipients]
    return {
        "total": len(DOCUMENTS),
        "sent": statuses.count(DocumentStatus.SENT),
        "printed": statuses.count(DocumentStatus.PRINTED),
        "archived": statuses.count(DocumentStatus.ARCHIVED),
    }

@app.route("/")
def index():
    return render_template_string(HTML, documents=DOCUMENTS, departments=DEPARTMENTS, **stats())

@app.route("/send", methods=["POST"])
def send_document():
    new_id = max(DOCUMENTS) + 1 if DOCUMENTS else 1
    sender_department_id = int(request.form["sender_department_id"])
    recipient_department_id = int(request.form["recipient_department_id"])
    DOCUMENTS[new_id] = OfficialDocument(
        id=new_id,
        document_number=request.form["document_number"],
        title=request.form["title"],
        sender_department_id=sender_department_id,
        book_date=date.today().isoformat(),
        file_name=request.form["file_name"],
        recipients=[DocumentRecipient(recipient_department_id, DocumentStatus.SENT)],
    )
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
