-- Demo seed data only. No real university records.
INSERT INTO Departments (DepartmentID, DepartmentName) VALUES
(1, 'Administration'),
(2, 'Registration'),
(3, 'Finance'),
(4, 'Academic Affairs'),
(5, 'IT Unit');

INSERT INTO Users (UserID, FullName, Username, PasswordHash, Role, DepartmentID) VALUES
(1, 'Demo Admin', 'admin.demo', 'HASHED_PASSWORD_PLACEHOLDER', 'Admin', 1),
(2, 'Department User', 'department.user', 'HASHED_PASSWORD_PLACEHOLDER', 'DepartmentUser', 2);

INSERT INTO OfficialDocuments (DocumentID, DocumentNumber, DocumentTitle, BookDate, SenderDepartmentID, FileName, StoragePath) VALUES
(1, 'D-2024-091', 'Administrative Circular', '2024-09-11', 1, 'administrative_circular.pdf', '/safe-demo-storage/administrative_circular.pdf'),
(2, 'D-2024-092', 'Reply to Department Request', '2024-09-11', 2, 'reply_letter.pdf', '/safe-demo-storage/reply_letter.pdf');

INSERT INTO DocumentRecipients (RecipientID, DocumentID, RecipientDepartmentID, Status) VALUES
(1, 1, 2, 'Received'),
(2, 1, 3, 'Printed'),
(3, 2, 1, 'Archived'),
(4, 2, 4, 'Sent');
