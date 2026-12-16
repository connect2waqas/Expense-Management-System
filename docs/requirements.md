# Software Requirements Specification (SRS)

## Personal Expense and Budget Management System

| Document Information | Details |
| --- | --- |
| Project Name | Personal Expense and Budget Management System |
| Document ID | EMS-SRS-001 |
| Version | 0.1 |
| Status | Draft |
| Development Team | 2 Members |
| Programming Language | Python |

## 1. Introduction

### 1.1 Purpose

The purpose of this Software Requirements Specification (SRS) is to define the functional and non-functional requirements of the Personal Expense and Budget Management System.

This document will serve as a common reference for both development team members throughout the planning, design, implementation, and testing phases of the project.

### 1.2 Scope

The Personal Expense and Budget Management System is designed to help users manage their personal finances through a Python-based application.

The system will provide the following capabilities:

- Record income and expense transactions.
- View, update, delete, and search transactions.
- Organize transactions into different categories.
- Create and manage monthly budgets.
- Calculate total income, expenses, and available balance.
- Generate financial summaries and reports.
- Store transaction records using JSON.
- Export financial records to CSV.

The initial version will use a Command-Line Interface (CLI).

The system is intended for personal financial record management. Online banking integration, automatic bank transactions, and cloud synchronization are outside the initial project scope.

### 1.3 Definitions, Acronyms, and Abbreviations

| Term | Definition |
| --- | --- |
| SRS | Software Requirements Specification. A document that defines the requirements of a software system. |
| CLI | Command-Line Interface. A text-based interface through which users interact with an application. |
| OOP | Object-Oriented Programming. A programming paradigm based on classes and objects. |
| JSON | JavaScript Object Notation. A lightweight format used for storing and exchanging structured data. |
| CSV | Comma-Separated Values. A file format used to store tabular data. |
| CRUD | Create, Read, Update, and Delete. The four basic operations for managing records. |
| Transaction | A financial record representing income or an expense. |
| Budget | A predefined spending limit for a specific period or category. |
| Persistence | The ability to store data so that it remains available after an application closes. |
| Validation | The process of checking whether user input satisfies defined rules. |

## 2. Overall Description

### 2.1 Product Perspective

The Personal Expense and Budget Management System is a standalone Python-based application designed for managing personal financial records.

The application will initially operate through a Command-Line Interface (CLI). It will use a modular architecture based on Object-Oriented Programming (OOP).

The system will store financial records locally using JSON files and provide CSV export functionality for users who want to analyze their financial records using spreadsheet software.

The application will operate independently without requiring an internet connection, online banking services, or external financial platforms.

### 2.2 Product Functions

The Personal Expense and Budget Management System will provide the following major functions:

1. **Transaction Management**
   - Record income and expense transactions.
   - View all recorded transactions.
   - Update existing transactions.
   - Delete transactions.
   - Search for transactions.

2. **Category Assignment and Filtering**
   - Organize transactions into financial categories.
   - Identify expenses belonging to different categories.

3. **Budget Management**
   - Set monthly budgets.
   - Track spending against defined budgets.
   - Notify users when spending approaches or exceeds the budget.
4. **Financial Reporting**
   - Calculate total income.
   - Calculate total expenses.
   - Calculate available balance.
   - Generate financial summaries.
   - Analyze expenses by category.

5. **Data Management**
   - Store financial records locally using JSON.
   - Retrieve previously saved records.
   - Export transaction records to CSV.

6. **User Interaction**
   - Provide a menu-driven Command-Line Interface.
   - Display appropriate messages and validation errors.
   - Allow users to navigate between application features.

### 2.3 User Classes and Characteristics

The initial version of the Personal Expense and Budget Management System will be designed for a single primary user.

**Primary User: Individual User**
The individual user will be responsible for managing personal financial records through the application's Command-Line Interface.

The expected characteristics of the user are:

- Basic knowledge of using a computer.
- Ability to navigate a Command-Line Interface.
- Ability to enter information using a keyboard.
- Basic understanding of income, expenses, categories, and budgets.
- No advanced programming or technical knowledge required.

The application will provide clear menus, instructions, and error messages to make interaction straightforward.

### 2.4 Operating Environment

The Personal Expense and Budget Management System will operate in the following environment:
**Hardware Requirements**

- A desktop or laptop computer.
- Keyboard and monitor.
- Sufficient local storage for application files and financial records.
**Software Requirements**
- Operating System: Windows 10 or later.
- Programming Language: Python 3.11 or later.
- Development Environment: Visual Studio Code.
- Data Storage: Local JSON files.
- Export Format: CSV.
**Execution Environment**
- The application will run locally on the user's computer.
- Internet connectivity will not be required during normal application usage.
- The application will use Python's built-in libraries wherever possible.

### 2.5 Design and Implementation Constraints

The development of the Personal Expense and Budget Management System will follow these constraints:

1. **Programming Language**
   - The application must be developed using Python 3.11 or later.

2. **Programming Paradigm**
   - Object-Oriented Programming (OOP) must be used to organize the application's core components.
   - The application must follow a modular architecture.

3. **User Interface**
   - The initial version must use a Command-Line Interface (CLI).
   - A graphical user interface is outside the initial development scope.

4. **Data Storage**
   - Financial records must be stored locally using JSON files.
   - CSV must be supported for exporting transaction records.

5. **External Dependencies**
   - Python's built-in libraries should be preferred.
   - External packages should only be introduced when they provide a necessary benefit.

6. **Development and Collaboration**
   - Git and GitHub must be used for version control and team collaboration.
   - Application components must be organized into separate modules.
   - Code should follow consistent naming conventions and formatting practices.

### 2.6 Assumptions and Dependencies

#### Assumptions

1. The application will initially be used by an individual user.
2. The user will enter income and expense information manually.
3. The user will provide accurate transaction amounts, dates, and categories.
4. The user will have access to a computer capable of running Python.
5. Financial records will be stored locally on the user's computer.
6. The user will be responsible for maintaining backups of important financial records.

#### Dependencies

1. Python 3.11 or later must be installed to execute the application.
2. The application requires permission to read and write files in its data directory.
3. The local file system must be accessible for storing and retrieving JSON records.
4. Python's built-in JSON and CSV libraries will be used for data management and export.
5. Git and GitHub will be used by the development team for version control and collaboration.

## 3. Specific Requirements

This section defines the detailed functional requirements of the Personal Expense and Budget Management System. Each requirement is assigned a unique identifier to make implementation, testing, and tracking easier.

### 3.1 Transaction Management

The system shall provide functionality for managing income and expense transactions.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-01 | The system shall allow users to add income transactions. |
| FR-02 | The system shall allow users to add expense transactions. |
| FR-03 | The system shall allow users to view all recorded transactions. |
| FR-04 | The system shall allow users to search for transactions using their unique transaction ID. |
| FR-05 | The system shall allow users to update existing transaction information. |
| FR-06 | The system shall allow users to delete existing transactions. |
| FR-07 | The system shall accept positive monetary amounts with no more than two decimal places and reject zero, negative, or invalid amounts. |
| FR-08 | The system shall require each transaction to have a unique identifier. |

### 3.2 Category Assignment and Filtering

The system shall provide a predefined list of transaction categories. Users shall select from the available categories when recording transactions. Creating, modifying, or deleting custom categories will not be supported in the initial version.
The system shall provide functionality to organize financial transactions into different categories.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-09 | The system shall allow users to select a category from a predefined list when adding a transaction. |
| FR-10 | The system shall associate each transaction with a category. |
| FR-11 | The system shall display the category associated with each transaction. |
| FR-12 | The system shall allow users to view transactions filtered by category. |
| FR-13 | The system shall validate category selection before saving a transaction. |

### 3.3 Budget Management

The system shall provide functionality to establish and monitor monthly spending budgets.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-14 | The system shall allow users to set an overall spending budget for a selected calendar month and year. |
| FR-15 | The system shall allow users to set spending budgets for individual categories within a selected calendar month and year. |
| FR-16 | The system shall calculate overall monthly spending using only expense transactions recorded within the selected calendar month and year. |
| FR-17 | The system shall calculate category-specific monthly spending using only expense transactions belonging to the selected category and calendar month. |
| FR-18 | The system shall display the budget amount, total spending, and remaining budget. |
| FR-19 | The system shall display a budget notification after an expense is added or updated, and when a budget summary is viewed, if the applicable monthly spending reaches or exceeds its budget limit. |
| FR-20 | The system shall allow users to update existing budget amounts. |
| FR-21 | The system shall allow users to delete existing budgets. |
| FR-22 | The system shall reject zero or negative budget amounts. |

### 3.4 Financial Reporting

The system shall provide financial reports to help users understand their income, expenses, and spending patterns.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-23 | The system shall calculate the total income for a selected period. |
| FR-24 | The system shall calculate the total expenses for a selected period. |
| FR-25 | The system shall calculate the net recorded balance for a selected period by subtracting total expenses from total income. |
| FR-26 | The system shall generate monthly financial summaries. |
| FR-27 | The system shall generate expense summaries by category. |
| FR-28 | The system shall allow users to filter financial reports by a selected date range, including both the start date and end date. |
| FR-29 | The system shall display the highest-spending category for a selected period. |
| FR-30 | The system shall display the total number of income and expense transactions. |

### 3.5 Data Storage and Management

The system shall provide functionality for storing, retrieving, and exporting financial records.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-31 | The system shall store transaction records in a local JSON file. |
| FR-32 | The system shall load previously saved transaction records when the application starts. |
| FR-33 | The system shall preserve financial records after the application closes. |
| FR-34 | The system shall update the stored JSON data whenever transaction records are added, updated, or deleted. |
| FR-35 | The system shall export transaction records to CSV format. |
| FR-36 | The system shall handle missing or inaccessible data files without unexpected application termination. |
| FR-37 | The system shall detect invalid or corrupted JSON data, display an appropriate error message, and preserve the original file without automatically overwriting it. |
| FR-38 | The system shall prevent accidental loss of existing financial records during data updates. |
| FR-54 | The system shall store budget records locally using JSON files. |
| FR-55 | The system shall load previously saved budget records when the application starts. |
| FR-56 | The system shall update stored budget records whenever budgets are added, updated, or deleted. |
| FR-57 | The system shall store transaction records in data/transactions.json. |
| FR-58 | The system shall store budget records in data/budgets.json. |
| FR-59 | The system shall initialize a missing data file with an empty JSON array only when the file does not exist. It shall not automatically replace an existing file containing invalid or corrupted data. |

### 3.6 Input Validation and Error Handling

The system shall validate user inputs and handle unexpected errors to maintain application reliability.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-39 | The system shall validate all required transaction fields before saving a transaction. |
| FR-40 | The system shall accept only valid numerical transaction amounts. |
| FR-41 | The system shall accept transaction dates in YYYY-MM-DD format and reject invalid calendar dates. |
| FR-42 | The system shall accept only supported transaction types, such as income and expense. |
| FR-43 | The system shall display meaningful error messages when users provide invalid information. |
| FR-44 | The system shall handle invalid menu selections without terminating the application unexpectedly. |
| FR-45 | The system shall handle file access and storage errors appropriately. |
| FR-46 | The system shall allow users to correct invalid information and retry an operation. |

### 3.7 User Interface Requirements

The system shall provide a simple, menu-driven Command-Line Interface (CLI) that allows users to access the application's features.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-47 | The system shall display a main menu when the application starts. |
| FR-48 | The main menu shall provide options for transaction management, category-based filtering, budget management, financial reports, and data export. |
| FR-49 | The system shall allow users to navigate between different application menus. |
| FR-50 | The system shall display transaction and financial information in a readable format. |
| FR-51 | The system shall display confirmation messages after successful operations. |
| FR-52 | The system shall request confirmation before permanently deleting a transaction or budget. |
| FR-53 | The system shall provide an option to exit safely and request user confirmation before closing the application. |

### 3.8 Transaction Data Requirements

Each financial transaction shall contain the following information:

| Field | Description | Requirement |
| --- | --- | --- |
| Transaction ID | Unique identifier for each transaction. | Required, automatically generated as a positive integer, and unique among stored transactions. |
| Transaction Type | Identifies whether the transaction represents income or expense. | Required; only income and expense are permitted. |
| Amount | Represents the monetary value of the transaction. | Required; must be positive and have no more than two decimal places. |
| Category | Identifies the financial category associated with the transaction. | Required; must be selected from the predefined categories. |
| Date | Represents when the transaction occurred. | Required; must follow YYYY-MM-DD format. |
| Description | Provides additional information about the transaction. | Optional. |

The system shall store all transaction amounts as positive monetary values. The transaction type shall determine whether an amount represents income or an expense. Expense amounts shall not be stored as negative values.
Once assigned, a transaction ID shall remain unchanged throughout the transaction's lifetime, including when other transaction fields are updated.

### 3.9 Budget Data Requirements

Each budget record shall contain the following information:

| Field | Description | Requirement |
| --- | --- | --- |
| Budget ID | Unique identifier for each budget. | Required, automatically generated as a positive integer, and unique among stored budgets. |
| Budget Type | Identifies whether the budget is overall or category-specific. | Required; only overall and category types are permitted. |
| Amount | Represents the maximum spending limit. | Required; must be positive and have no more than two decimal places. |
| Month | Identifies the calendar month associated with the budget. | Required; must be an integer between 1 and 12. |
| Year | Identifies the calendar year associated with the budget. | Required; must be a valid four-digit year. |
| Category | Identifies the category associated with a category-specific budget. | Required for category budgets and not applicable to overall budgets. |

Once assigned, a budget ID shall remain unchanged throughout the budget's lifetime, including when its amount or other budget information is updated.
The system shall prevent duplicate budgets for the same budget type and reporting period. For category-specific budgets, each category shall have at most one budget for a given month and year.
A category-specific budget shall only be associated with a predefined expense category. Income categories shall not be eligible for budget assignment.

### 3.10 Predefined Transaction Categories

The system shall provide predefined categories based on the transaction type.
**Income Categories**

- Salary
- Freelancing
- Business
- Investment
- Gift
- Other
**Expense Categories**

- Food
- Transport
- Education
- Shopping
- Healthcare
- Entertainment
- Bills
- Other

The system shall display only the appropriate categories for the selected transaction type. Users shall not be allowed to create, modify, or delete categories in the initial version.

### 3.11 CSV Export Requirements

The system shall provide functionality for exporting financial transaction records into CSV format.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-60 | The system shall allow users to export all recorded transactions into a CSV file. |
| FR-61 | The exported CSV file shall contain a header row identifying each transaction field. |
| FR-62 | The exported CSV file shall include transaction ID, type, amount, category, date, and description. |
| FR-63 | The system shall preserve the YYYY-MM-DD date format in exported transaction records. |
| FR-64 | The system shall allow users to specify the destination path for an exported CSV file. |
| FR-65 | The system shall display a confirmation message when CSV export is completed successfully. |
| FR-66 | The system shall display an appropriate error message when CSV export fails. |

### 3.12 Empty-State Handling Requirements

The system shall handle situations in which no financial records are available.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-67 | The system shall display an appropriate message when no transaction records are available. |
| FR-68 | The system shall display an appropriate message when no budget records are available. |
| FR-69 | The system shall display an appropriate message when a search or date-range filter returns no matching transactions. |
| FR-70 | The system shall display zero values for financial calculations when no applicable transactions exist. |
| FR-71 | The system shall generate a CSV file containing the appropriate header row when no transaction records are available for export. |

### 3.13 Currency Requirements

The Personal Expense and Budget Management System shall use Pakistani Rupee (PKR) as its only supported currency in the initial version.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-72 | The system shall use Pakistani Rupee (PKR) for all financial transactions and budgets. |
| FR-73 | The system shall display monetary amounts using a consistent PKR currency representation. |
| FR-74 | The system shall not perform foreign currency conversion in the initial version. |

### 3.14 JSON Data Format Requirements

The system shall use a consistent JSON structure for storing transaction and budget records.

| Requirement ID | Requirement Description |
| --- | --- |
| FR-75 | The transactions.json file shall contain a JSON array of transaction objects. |
| FR-76 | The budgets.json file shall contain a JSON array of budget objects. |
| FR-77 | JSON object keys shall follow the agreed snake_case naming convention. |
| FR-78 | Monetary amounts shall be serialized as decimal strings with no more than two decimal places. |
| FR-79 | Transaction dates shall be stored as strings in YYYY-MM-DD format. |
| FR-80 | Overall budget records shall use null for the category field. |
| FR-81 | Category-specific budget records shall contain a valid predefined expense category. |

## 4. Non-Functional Requirements

This section defines the quality attributes and operational expectations of the Personal Expense and Budget Management System. These requirements describe how reliably, efficiently, securely, and maintainably the system should operate.

### 4.1 Usability

| Requirement ID | Requirement Description |
| --- | --- |
| NFR-01 | The system shall provide a simple and understandable Command-Line Interface. |
| NFR-02 | The system shall display clear instructions for available operations. |
| NFR-03 | The system shall display meaningful messages after successful and unsuccessful operations. |
| NFR-04 | The system shall use consistent menu options and navigation throughout the application. |
| NFR-05 | The system shall allow users to correct invalid inputs without restarting the application. |

### 4.2 Reliability

| Requirement ID | Requirement Description |
| --- | --- |
| NFR-06 | The system shall perform financial calculations consistently and accurately. |
| NFR-07 | The system shall preserve previously saved financial records when an operation fails. |
| NFR-08 | The system shall handle unexpected application errors without unnecessary termination. |
| NFR-09 | The system shall detect missing or corrupted data files and display appropriate error messages. |
| NFR-10 | The system shall ensure that successfully saved transactions remain available after application restart. |
| NFR-11 | The system shall avoid partially writing financial records when a storage operation fails. |

### 4.3 Performance

| Requirement ID | Requirement Description |
| --- | --- |
| NFR-12 | The system shall display the main menu within 2 seconds of application startup under normal operating conditions. |
| NFR-13 | The system shall complete common transaction operations within 2 seconds when processing up to 10,000 records on the agreed test computer. |
| NFR-14 | The system shall generate financial summaries for up to 10,000 records within 3 seconds on the agreed test computer. |
| NFR-15 | The system shall use memory and processing resources efficiently during normal operation. |
| NFR-16 | The system shall avoid unnecessary repeated reading and writing of financial records. |

### 4.4 Security

| Requirement ID | Requirement Description |
| --- | --- |
| NFR-17 | The system shall store financial records in its designated local data directory. |
| NFR-18 | The system shall not transmit financial records to external services or online platforms. |
| NFR-19 | The system shall not request or store online banking credentials. |
| NFR-20 | The system shall rely on operating system file permissions to restrict access to locally stored financial records. |
| NFR-21 | The system shall avoid exposing unnecessary internal system information in user-facing error messages. |

### 4.5 Maintainability

| Requirement ID | Requirement Description |
| --- | --- |
| NFR-22 | The system shall follow a modular architecture in which each module has clearly defined responsibilities. |
| NFR-23 | The source code shall follow consistent naming conventions and formatting practices. |
| NFR-24 | The system shall use reusable functions and methods to reduce unnecessary code duplication. |
| NFR-25 | The core application components shall include appropriate documentation and code comments where necessary. |
| NFR-26 | The system shall support testing of individual modules independently. |
| NFR-27 | Changes to one module should not require unnecessary modifications to unrelated modules. |

### 4.6 Portability

| Requirement ID | Requirement Description |
| --- | --- |
| NFR-28 | The system shall run on supported Windows operating systems with Python 3.11 or later installed. |
| NFR-29 | The system shall use relative paths or appropriate path-handling utilities to locate application data files. |
| NFR-30 | The system shall not depend on development-machine-specific file paths. |
| NFR-31 | The application source code and required documentation shall be transferable through the GitHub repository. |

### 4.7 Data Integrity

Data integrity refers to maintaining the accuracy, consistency, and correctness of financial records throughout their lifecycle.

| Requirement ID | Requirement Description |
| --- | --- |
| NFR-32 | The system shall maintain the accuracy and consistency of stored financial records. |
| NFR-33 | The system shall ensure that financial calculations use consistent monetary precision. |
| NFR-34 | The system shall update financial summaries and budget calculations when transactions are added, updated, or deleted. |
| NFR-35 | The system shall not silently modify or discard valid financial records during data processing. |

## 5. Business Rules

This section defines the financial and operational rules that govern the behavior of the Personal Expense and Budget Management System. All application modules shall follow these rules consistently.

| Rule ID | Business Rule |
| --- | --- |
| BR-01 | The system shall support Pakistani Rupee (PKR) as its only currency. |
| BR-02 | Every transaction shall have exactly one transaction type: income or expense. |
| BR-03 | Transaction amounts shall always be positive and contain no more than two decimal places. |
| BR-04 | Each transaction shall be assigned a predefined category appropriate to its transaction type. |
| BR-05 | Budget amounts shall always be positive monetary values. |
| BR-06 | Only expense transactions shall contribute to budget spending calculations. |
| BR-07 | Every budget shall be associated with a specific calendar month and year. |
| BR-08 | Only one overall budget shall exist for a given month and year. |
| BR-09 | Only one category-specific budget shall exist for a particular category, month, and year. |
| BR-10 | Budget notifications shall appear when applicable spending reaches or exceeds the budget limit. |
| BR-11 | The net recorded balance shall equal total recorded income minus total recorded expenses for the selected period. |
| BR-12 | Financial report date ranges shall include both the starting date and ending date. |
| BR-13 | Overall and category-specific budgets shall not include opening balances or actual bank account balances. |
| BR-14 | Updating a transaction or budget shall not change its unique identifier. |

## 6. Use Cases

This section describes the primary interactions between the user and the Personal Expense and Budget Management System.

### 6.1 Use Case: Add Expense

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-01 |
| Use Case Name | Add Expense |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the Add Expense option. |

#### Add Expense Main Success Flow

1. The user selects Add Expense.
2. The system requests the transaction amount.
3. The user enters a positive monetary amount.
4. The system requests an expense category.
5. The user selects a predefined category.
6. The system requests the transaction date.
7. The user enters a valid date.
8. The system requests an optional description.
9. The system validates the entered information.
10. The system generates a unique transaction ID.
11. The system saves the transaction in transactions.json.
12. The system displays a success message.
**Alternative Flow**

- If the amount is invalid, the system displays an error and requests valid input.
- If the date is invalid, the system requests a valid date.
- If the storage operation fails, the system displays an appropriate error message and preserves existing records.

**Postconditions**
A successfully added expense is stored permanently and becomes available for transaction searches, financial reports, and applicable budget calculations.

### 6.2 Use Case: Add Income

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-02 |
| Use Case Name | Add Income |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the Add Income option. |

#### Add Income Main Success Flow

1. The user selects Add Income.
2. The system requests the income amount.
3. The user enters a positive monetary amount.
4. The system displays the predefined income categories.
5. The user selects an income category.
6. The system requests the transaction date.
7. The user enters a valid date.
8. The system requests an optional description.
9. The system validates the entered information.
10. The system generates a unique transaction ID.
11. The system saves the income transaction in transactions.json.
12. The system displays a success message.

#### Alternative Flow

- If the amount is invalid, the system displays an error and requests valid input.
- If the selected category is not a predefined income category, the system rejects the selection.
- If the date is invalid, the system requests a valid date.
- If the storage operation fails, the system displays an appropriate error message and preserves existing records.

#### Postconditions

A successfully added income transaction is stored permanently and becomes available for transaction searches and financial reports. It contributes to the net recorded balance.

### 6.3 Use Case: View Transactions

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-03 |
| Use Case Name | View Transactions |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the View Transactions option. |

#### View Transactions Main Success Flow

1. The user selects View Transactions.
2. The system retrieves all stored transaction records from transactions.json.
3. The system displays the available transactions.
4. Each transaction displays its ID, type, amount, category, date, and description.
5. The user reviews the displayed financial records.
6. The user returns to the main menu.

#### View Transactions Alternative Flow

- If no transactions exist, the system displays an appropriate empty-state message.
- If the transaction file cannot be accessed, the system displays an appropriate error message.
- If the stored JSON data is invalid, the system reports the problem without overwriting the original file.

#### View Transactions Postconditions

All available transaction records are displayed without modifying or deleting the stored financial information.

### 6.4 Use Case: Search and Filter Transactions

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-04 |
| Use Case Name | Search and Filter Transactions |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the Search or Filter Transactions option. |

#### Search and Filter Main Success Flow

1. The user selects Search or Filter Transactions.
2. The system displays the available search and filtering options.
3. The user selects a search or filtering method.
4. The system requests the required search criteria.
5. The user enters a transaction ID, selects a category, or provides a date range.
6. The system validates the supplied search criteria.
7. The system retrieves matching transaction records.
8. The system displays the matching transactions.
9. The user reviews the results.

#### Search and Filter Alternative Flow

- If the transaction ID is invalid, the system displays an appropriate error message.
- If no matching transactions exist, the system displays an appropriate empty-state message.
- If the date range is invalid, the system requests valid dates.
- If the storage operation fails, the system displays an appropriate error message.

#### Search and Filter Postconditions

The matching transaction records are displayed without modifying the original financial records.

### 6.5 Use Case: Update Transaction

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-05 |
| Use Case Name | Update Transaction |
| Primary Actor | Individual User |
| Preconditions | The application is running and the selected transaction exists. |
| Trigger | The user selects the Update Transaction option. |

#### Update Transaction Main Success Flow

1. The user selects Update Transaction.
2. The system requests the transaction ID.
3. The user enters the ID of the transaction to update.
4. The system searches for the specified transaction.
5. The system displays the existing transaction information.
6. The user selects the fields to modify.
7. The system requests the updated information.
8. The user enters the new transaction information.
9. The system validates all updated fields.
10. The system preserves the original transaction ID.
11. The system updates the transaction record in transactions.json.
12. The system refreshes the relevant financial summaries and budget calculations.
13. The system displays a success message.

#### Update Transaction Alternative Flow

- If the transaction ID does not exist, the system displays an appropriate message.
- If the updated amount is invalid, the system requests a valid amount.
- If the updated category does not match the transaction type, the system rejects the category.
- If the updated date is invalid, the system requests a valid date.
- If the storage operation fails, the system displays an appropriate error message and preserves the original transaction record.

#### Update Transaction Postconditions

The transaction is updated successfully, its original unique identifier remains unchanged, and all affected financial calculations reflect the updated information.

### 6.6 Use Case: Delete Transaction

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-06 |
| Use Case Name | Delete Transaction |
| Primary Actor | Individual User |
| Preconditions | The application is running and the selected transaction exists. |
| Trigger | The user selects the Delete Transaction option. |

#### Delete Transaction Main Success Flow

1. The user selects Delete Transaction.
2. The system requests the transaction ID.
3. The user enters the ID of the transaction to delete.
4. The system searches for the specified transaction.
5. The system displays the transaction information.
6. The system requests confirmation before deletion.
7. The user confirms the deletion.
8. The system removes the transaction from the stored records.
9. The system updates the relevant financial summaries and budget calculations.
10. The system displays a successful deletion message.

#### Delete Transaction Alternative Flow

- If the transaction ID does not exist, the system displays an appropriate message.
- If the user cancels the deletion, the transaction remains unchanged.
- If the storage operation fails, the system displays an appropriate error message and preserves the original transaction records.

#### Delete Transaction Postconditions

The confirmed transaction is removed from the active transaction records. Related financial summaries and budget calculations reflect its removal.

### 6.7 Use Case: Create Budget

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-07 |
| Use Case Name | Create Budget |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the Create Budget option. |

#### Create Budget Main Success Flow

1. The user selects Create Budget.
2. The system displays the available budget types.
3. The user selects either an overall budget or a category-specific budget.
4. The system requests the budget amount.
5. The user enters a positive monetary amount.
6. The system requests the calendar month and year.
7. If a category-specific budget is selected, the system displays the predefined expense categories.
8. The user selects an expense category.
9. The system validates the entered information.
10. For an overall budget, the system checks whether an overall budget already exists for the selected month and year. For a category-specific budget, the system checks whether a budget already exists for the selected expense category, month, and year.
11. The system generates a unique budget ID.
12. The system saves the budget record in budgets.json.
13. The system displays a success message.

#### Create Budget Alternative Flow

- If the budget amount is zero, negative, or invalid, the system requests a valid amount.
- If the selected month or year is invalid, the system requests valid information.
- If an income category is selected, the system rejects the selection.
- If a duplicate budget already exists, the system displays an appropriate message.
- If the storage operation fails, the system displays an error message and preserves existing budget records.

#### Create Budget Postconditions

The newly created budget is stored permanently and becomes available for budget monitoring and financial reporting.

### 6.8 Use Case: View Budget Summary

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-08 |
| Use Case Name | View Budget Summary |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the View Budget Summary option. |

#### View Budget Summary Main Success Flow

1. The user selects View Budget Summary.
2. The system requests the calendar month and year.
3. The user selects the required reporting period.
4. The system retrieves the applicable budget records from budgets.json.
5. The system retrieves relevant expense transactions from transactions.json.
6. The system calculates total spending for each applicable budget.
7. The system calculates the remaining budget amount.
8. The system checks whether any applicable budget has reached or exceeded its spending limit.
9. The system displays the budget amount, total spending, remaining amount, and budget status.
10. The user reviews the budget summary.

#### View Budget Summary Alternative Flow

- If no budgets exist for the selected period, the system displays an appropriate message.
- If no expenses exist, the system displays zero spending.
- If spending reaches or exceeds a budget limit, the system displays a budget notification.
- If stored financial data is unavailable or invalid, the system displays an appropriate error message.

#### View Budget Summary Postconditions

The requested budget summary is displayed without modifying the stored transaction or budget records.

### 6.9 Use Case: Update Budget

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-09 |
| Use Case Name | Update Budget |
| Primary Actor | Individual User |
| Preconditions | The application is running and the selected budget exists. |
| Trigger | The user selects the Update Budget option. |

#### Update Budget Main Success Flow

1. The user selects Update Budget.
2. The system requests the budget ID.
3. The user enters the ID of the budget to update.
4. The system searches for the specified budget.
5. The system displays the existing budget information.
6. The system requests the updated budget amount.
7. The user enters a positive monetary amount.
8. The system validates the updated amount.
9. The system updates the existing budget record in budgets.json.
10. The system preserves the original budget ID, budget type, and reporting period.
11. The system displays a success message.

#### Update Budget Alternative Flow

- If the budget ID does not exist, the system displays an appropriate message.
- If the updated amount is zero, negative, or invalid, the system requests a valid amount.
- If the storage operation fails, the system displays an appropriate error message and preserves the original budget record.

#### Update Budget Postconditions

The budget amount is updated successfully, its original unique identifier remains unchanged, and the budget summary reflects the updated amount.

### 6.10 Use Case: Delete Budget

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-10 |
| Use Case Name | Delete Budget |
| Primary Actor | Individual User |
| Preconditions | The application is running and the selected budget exists. |
| Trigger | The user selects the Delete Budget option. |

#### Delete Budget Main Success Flow

1. The user selects Delete Budget.
2. The system requests the budget ID.
3. The user enters the ID of the budget to delete.
4. The system searches for the specified budget.
5. The system displays the budget information.
6. The system requests confirmation before deletion.
7. The user confirms the deletion.
8. The system removes the selected budget from budgets.json.
9. The system displays a successful deletion message.

#### Delete Budget Alternative Flow

- If the budget ID does not exist, the system displays an appropriate message.
- If the user cancels the deletion, the budget remains unchanged.
- If the storage operation fails, the system displays an appropriate error message and preserves the original budget records.

#### Delete Budget Postconditions

The confirmed budget is removed from the stored budget records. Associated transaction records remain unchanged.

### 6.11 Use Case: Generate Financial Report

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-11 |
| Use Case Name | Generate Financial Report |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the Financial Reports option. |

#### Generate Financial Report Main Success Flow

1. The user selects Financial Reports.
2. The system displays the available reporting options.
3. The user selects a reporting period or enters a custom date range.
4. The system validates the selected reporting period.
5. The system retrieves the relevant transaction records.
6. The system calculates total recorded income.
7. The system calculates total recorded expenses.
8. The system calculates the net recorded balance.
9. The system calculates expense totals for individual categories.
10. The system identifies the highest-spending category.
11. The system calculates the total number of income and expense transactions.
12. The system displays the financial report.
13. The user reviews the generated report.

#### Generate Financial Report Alternative Flow

- If the selected date range is invalid, the system requests valid dates.
- If no transactions exist for the selected period, the system displays an appropriate empty-state message and zero financial totals.
- If stored financial data is invalid or unavailable, the system displays an appropriate error message.

#### Generate Financial Report Postconditions

The requested financial report is displayed without modifying the original transaction records.

### 6.12 Use Case: Export Transactions to CSV

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-12 |
| Use Case Name | Export Transactions to CSV |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the Export Data option. |

#### Export Transactions to CSV Main Success Flow

1. The user selects Export Data.
2. The system asks the user to specify the destination path for the CSV file.
3. The user provides a valid destination path.
4. The system retrieves all stored transaction records.
5. The system creates a CSV file containing the required transaction fields.
6. The system writes a header row containing the transaction field names.
7. The system writes the available transaction records into the CSV file.
8. The system completes the export operation.
9. The system displays a success message and the exported file location.

#### Export Transactions to CSV Alternative Flow

- If no transaction records exist, the system creates a CSV file containing the header row only.
- If the destination path is invalid, the system displays an appropriate error message.
- If the destination file cannot be created or written, the system displays an appropriate error message.
- If the user cancels the export operation, the system returns to the previous menu.

#### Export Transactions to CSV Postconditions

A CSV file containing the exported transaction records is available at the specified destination. The original JSON transaction records remain unchanged.

### 6.13 Use Case: Exit Application

| Attribute | Description |
| --- | --- |
| Use Case ID | UC-13 |
| Use Case Name | Exit Application |
| Primary Actor | Individual User |
| Preconditions | The application is running. |
| Trigger | The user selects the Exit option. |

#### Exit Application Main Success Flow

1. The user selects Exit.
2. The system requests confirmation before closing the application.
3. The user confirms the exit operation.
4. The system ensures that all completed storage operations have finished.
5. The system releases any resources used by the application.
6. The system terminates execution.
7. The application closes successfully.

#### Exit Application Alternative Flow

- If the user cancels the exit operation, the system returns to the main menu.
- If a storage operation is unsuccessful, the system displays an appropriate error message before terminating.

#### Exit Application Postconditions

The application terminates gracefully. All successfully saved transaction and budget records remain available for future application sessions.

## 7. Acceptance Criteria

The Personal Expense and Budget Management System shall be considered acceptable when all defined functional and non-functional requirements have been implemented and verified through appropriate testing.

The following acceptance criteria define the expected results for the major application features.

| Acceptance ID | Acceptance Criteria |
| --- | --- |
| AC-01 | Users shall be able to add valid income and expense transactions successfully. |
| AC-02 | The system shall reject invalid transaction amounts, dates, and categories. |
| AC-03 | Every transaction shall receive a unique identifier that remains unchanged when updated. |
| AC-04 | Users shall be able to view, search, filter, update, and delete transactions successfully. |
| AC-05 | The system shall correctly calculate total income, total expenses, and net recorded balance. |
| AC-06 | Users shall be able to create, view, update, and delete overall and category-specific budgets. |
| AC-07 | The system shall reject duplicate overall budgets for the same month and year, and duplicate category-specific budgets for the same category, month, and year. |
| AC-08 | The system shall correctly calculate monthly and category-specific spending and remaining budgets. |
| AC-09 | The system shall display budget notifications when spending reaches or exceeds the applicable budget limit. |
| AC-10 | Transaction and budget records shall remain available after the application is closed and restarted. |
| AC-11 | The system shall preserve existing financial records when JSON data is invalid or a storage operation fails. |
| AC-12 | The system shall generate accurate financial reports for the selected date range. |
| AC-13 | The system shall successfully export transaction records to CSV format. |
| AC-14 | The system shall handle empty transaction and budget collections without unexpected termination. |
| AC-15 | The application shall provide a working menu-driven CLI and terminate safely when the user selects Exit. |
| AC-16 | The application shall operate according to the documented Windows and Python environment requirements. |
| AC-17 | The application shall display the main menu within 2 seconds of startup on the agreed test computer. |
| AC-18 | Common transaction operations shall complete within 2 seconds when processing up to 10,000 records on the agreed test computer. |
| AC-19 | Financial summaries for up to 10,000 records shall be generated within 3 seconds on the agreed test computer. |
| AC-20 | Financial records shall remain stored locally and shall not be transmitted to external services during normal application operation. |
