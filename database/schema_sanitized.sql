-- Official Documents Workflow & Archive System
-- Sanitized demo schema for public GitHub portfolio.
-- No real university data, no production credentials, no private names.

CREATE TABLE Departments (
    DepartmentID INT PRIMARY KEY,
    DepartmentName NVARCHAR(150) NOT NULL,
    IsActive BIT NOT NULL DEFAULT 1
);

CREATE TABLE Users (
    UserID INT PRIMARY KEY,
    FullName NVARCHAR(150) NOT NULL,
    Username NVARCHAR(80) NOT NULL UNIQUE,
    PasswordHash NVARCHAR(255) NOT NULL,
    Role NVARCHAR(50) NOT NULL,
    DepartmentID INT NULL,
    FOREIGN KEY (DepartmentID) REFERENCES Departments(DepartmentID)
);

CREATE TABLE OfficialDocuments (
    DocumentID INT PRIMARY KEY,
    DocumentNumber NVARCHAR(80) NOT NULL,
    DocumentTitle NVARCHAR(250) NOT NULL,
    BookDate DATE NOT NULL,
    SenderDepartmentID INT NOT NULL,
    FileName NVARCHAR(255) NOT NULL,
    StoragePath NVARCHAR(500) NOT NULL,
    CreatedAt DATETIME NOT NULL DEFAULT GETDATE(),
    FOREIGN KEY (SenderDepartmentID) REFERENCES Departments(DepartmentID)
);

CREATE TABLE DocumentRecipients (
    RecipientID INT PRIMARY KEY,
    DocumentID INT NOT NULL,
    RecipientDepartmentID INT NOT NULL,
    Status NVARCHAR(50) NOT NULL DEFAULT 'Sent',
    ReceivedAt DATETIME NULL,
    PrintedAt DATETIME NULL,
    ArchivedAt DATETIME NULL,
    FOREIGN KEY (DocumentID) REFERENCES OfficialDocuments(DocumentID),
    FOREIGN KEY (RecipientDepartmentID) REFERENCES Departments(DepartmentID)
);

CREATE TABLE AuditLog (
    AuditID INT PRIMARY KEY,
    DocumentID INT NOT NULL,
    UserID INT NOT NULL,
    Action NVARCHAR(100) NOT NULL,
    CreatedAt DATETIME NOT NULL DEFAULT GETDATE(),
    Notes NVARCHAR(500) NULL,
    FOREIGN KEY (DocumentID) REFERENCES OfficialDocuments(DocumentID),
    FOREIGN KEY (UserID) REFERENCES Users(UserID)
);
