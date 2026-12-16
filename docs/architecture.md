# Software Architecture Document

## 1. System Overview

### 1.1 Purpose

The Personal Expense and Budget Management System is a standalone, command-line Python application designed to help an individual manage personal income, expenses, and monthly budgets.

The system provides functionality for recording financial transactions, organizing transactions by predefined categories, managing monthly budgets, generating financial reports, and exporting transaction records to CSV files.

### 1.2 System Scope

The initial version of the system will support:

- Recording income and expense transactions.
- Viewing, searching, filtering, updating, and deleting transactions.
- Creating, viewing, updating, and deleting monthly budgets.
- Tracking overall and category-specific expenses against budgets.
- Generating financial summaries and reports.
- Exporting transaction records to CSV files.
- Persisting application data locally using JSON files.

### 1.3 Architectural Constraints

The system will follow these constraints:

- **Application type:** Standalone command-line application.
- **Programming language:** Python 3.11 or later.
- **Operating system:** Windows 10 or later.
- **Data storage:** Local JSON files.
- **Data export:** CSV files.
- **Currency:** Pakistani Rupee (PKR).
- **User model:** Single individual user.
- **Internet connectivity:** Not required.
- **External database:** Not required in the initial version.

### 1.4 Architectural Goals

The architecture is designed to achieve the following goals:

1. **Modularity:** Divide the application into independent modules with clearly defined responsibilities.
2. **Maintainability:** Make the system easy to understand, debug, modify, and extend.
3. **Separation of concerns:** Keep user interaction, business logic, data models, and storage operations separate.
4. **Data integrity:** Protect existing financial records from accidental loss or corruption.
5. **Reusability:** Design components that can be reused across different parts of the application.
6. **Testability:** Make individual components testable without depending on the entire application.

## 2. Architectural Style

### 2.1 Selected Architectural Pattern

The application will follow a **Layered Architecture** combined with modular programming principles.

The system is divided into logical layers, each responsible for a specific aspect of the application. This separation reduces coupling, improves maintainability, and makes individual components easier to test.

### 2.2 Architectural Layers

The application consists of the following layers:

#### 2.2.1 Presentation Layer

**Package:** `expense_tracker/cli/`

Responsible for interacting with the user through the command-line interface.

Responsibilities:

- Display application menus and options.
- Collect and display user input.
- Invoke appropriate service operations.
- Present results and error messages.

The presentation layer must not directly read or write JSON files or implement financial business rules.

#### 2.2.2 Business Logic Layer

**Package:** `expense_tracker/services/`

Responsible for implementing the application's core business operations.

Responsibilities:

- Manage income and expense transactions.
- Apply transaction validation and business rules.
- Manage overall and category-specific budgets.
- Calculate financial summaries.
- Generate reports.
- Coordinate operations between models and storage components.

#### 2.2.3 Domain Model Layer

**Package:** `expense_tracker/models/`

Responsible for representing the application's core financial entities.

Primary entities:

- `Transaction`
- `Budget`

Responsibilities:

- Represent transaction and budget data.
- Define the structure of domain objects.
- Maintain appropriate entity-level constraints.

Models should remain independent of the command-line interface and persistence implementation.

#### 2.2.4 Persistence Layer

**Package:** `expense_tracker/storage/`

Responsible for storing and retrieving application data.

Responsibilities:

- Read transaction data from JSON files.
- Write transaction data to JSON files.
- Read and write budget data.
- Handle missing or corrupted data files safely.
- Preserve data integrity during write operations.
- Support reliable serialization and deserialization.

#### 2.2.5 Utility Layer

**Package:** `expense_tracker/utils/`

Provides reusable functionality shared across application components.

Responsibilities may include:

- Input and data validation helpers.
- Date-related utilities.
- Currency and decimal handling helpers.
- Common constants and reusable functions.

### 2.3 Layer Interaction and Dependency Rules

The application will follow these dependency rules:

1. The presentation layer communicates with the business logic layer.
2. The business logic layer coordinates domain models and persistence operations.
3. The domain model layer must not depend on the presentation or persistence layers.
4. The persistence layer is responsible for file access and data serialization.
5. The persistence layer may depend on domain models to perform serialization and deserialization.
6. The utility layer provides reusable functionality without depending on higher-level application layers.
7. Direct file access from the presentation layer is prohibited.
8. Circular dependencies between modules must be avoided.
9. The transaction service may invoke the budget service through a clearly defined interface after a successful transaction addition, update, or deletion. The budget service must not depend on the transaction service. This one-directional dependency prevents circular dependencies between services.

### 2.4 Architectural Rationale

Layered architecture is selected because it provides:

- Clear separation of responsibilities.
- Easier debugging and testing.
- Better code organization.
- Reduced coupling between components.
- Flexibility to modify or replace individual components.
- A maintainable foundation for future enhancements.

## 3. Component and Module Structure

### 3.1 Proposed Project Structure

The application will use the following modular directory structure:

```text
Expense-Management-System/
│
├── expense_tracker/
│   ├── __init__.py
│   ├── main.py
│   │
│   ├── cli/
│   │   └── __init__.py
│   │
│   ├── models/
│   │   └── __init__.py
│   │
│   ├── services/
│   │   └── __init__.py
│   │
│   ├── storage/
│   │   └── __init__.py
│   │
│   └── utils/
│       └── __init__.py
│
├── data/
│   └── .gitkeep
│
├── docs/
│   ├── architecture.md
│   ├── requirements.md
│   └── diagrams/
│
├── tests/
│   └── .gitkeep
│
├── requirements.txt
├── README.md
└── .gitignore
```

The structure separates application source code, persistent data, documentation, and automated tests.

### 3.2 Component Responsibilities

#### 3.2.1 Transaction Management Component

Responsible for managing financial transactions.

Key operations:

- Add income transactions.
- Add expense transactions.
- Retrieve transaction records.
- Search and filter transactions.
- Update existing transactions.
- Delete transactions.

#### 3.2.2 Budget Management Component

Responsible for managing monthly spending limits.

Key operations:

- Create overall monthly budgets.
- Create category-specific monthly budgets.
- Retrieve budget information.
- Update and delete budgets.
- Calculate budget utilization.
- Generate budget alerts when spending reaches or exceeds the applicable limit.

#### 3.2.3 Financial Reporting Component

Responsible for calculating and presenting financial information.

Key operations:

- Calculate total income.
- Calculate total expenses.
- Calculate net recorded balance.
- Generate monthly financial summaries.
- Generate reports for specified date ranges.
- Calculate category-wise spending.

#### 3.2.4 Data Persistence Component

Responsible for managing locally stored application records.

Key operations:

- Load transaction records from JSON.
- Save transaction records to JSON.
- Load budget records from JSON.
- Save budget records to JSON.
- Initialize missing data files safely.
- Detect invalid or corrupted JSON data.
- Protect existing records during write operations.

#### 3.2.5 CSV Export Component

Responsible for exporting transaction records into CSV format.

Key operations:

- Export transaction records.
- Generate structured CSV files.
- Include the required transaction fields in exported files.

### 3.3 Application Entry Point

The `expense_tracker/main.py` module will serve as the application's entry point.

Its responsibilities will include:

- Initializing the application.
- Setting up required components.
- Starting the command-line interface.
- Managing the application's main execution flow.

The entry point should remain lightweight. Business operations and file-handling logic must be implemented in their respective modules.

#### 3.3.1 Application Startup Sequence

The application entry point will coordinate the initialization of the application's core components before starting the command-line interface.

The startup sequence will follow these steps:

1. Resolve the application root directory.
2. Determine the location of the application's data directory.
3. Ensure that the required data directory exists.
4. Initialize missing transaction and budget JSON files with empty JSON arrays, but only when the files do not already exist.
5. Load and validate existing transaction and budget records through the persistence layer.
6. Initialize the required application services.
7. Start the command-line interface.

If an existing JSON file contains invalid or corrupted data, the application must report the problem and preserve the original file. It must not replace the existing file with an empty JSON array.

The entry point will coordinate initialization but will not directly implement data validation, financial calculations, or file-handling operations.

#### 3.3.2 Data Path Resolution

The application will use Python's `pathlib` module to resolve filesystem paths.

The project root directory will be determined relative to the location of the application entry-point file rather than relying on the current working directory.

The data directory and its associated JSON files will be resolved relative to this project root:

- `data/transactions.json`
- `data/budgets.json`

Path construction will be centralized in a reusable path-management utility to avoid duplicating filesystem path logic across application modules.

The application must not depend on absolute paths specific to a developer's computer.

This approach ensures that the application can locate its data files consistently when launched from different working directories and satisfies the project's portability requirements.

### 3.4 Module Organization Principles

The project will follow these principles:

1. Each module should have a clearly defined responsibility.
2. Related functionality should be grouped into appropriate packages.
3. Business logic should not be implemented inside the application entry point.
4. File operations should remain isolated within the persistence layer.
5. Shared functionality should be placed in the utility package when appropriate.
6. Modules should be designed to support independent testing.
7. New functionality should be added without unnecessarily modifying unrelated components.

## 4. Component Interaction and Data Flow

### 4.1 Overview

Components communicate through clearly defined interfaces. The command-line interface sends user requests to the business logic layer, which coordinates domain models and persistence operations.

This approach keeps individual components independent and prevents direct file access from the presentation layer.

### 4.2 Add Expense Workflow

When a user adds an expense, the application follows this sequence:

1. The CLI collects the transaction details from the user.
2. The transaction service receives the submitted information.
3. The service validates the transaction against the defined business rules.
4. A Transaction domain object is created with a unique identifier.
5. The storage component serializes the transaction and persists it in `transactions.json`.
6. After successful persistence, the relevant budget service checks the applicable overall and category-specific budgets.
7. The CLI displays a success message and any applicable budget warning.

If validation or persistence fails, the application must report
the error and must not indicate that the transaction was
successfully added.

If the transaction is saved successfully but subsequent budget
checking fails, the application must still report that the
transaction was saved. It must separately inform the user that
the budget status could not be calculated. A failure in budget
checking must not cause the application to report the saved
transaction as unsuccessful or attempt to save it again.

### 4.3 View Transactions Workflow

When a user requests transaction records:

1. The CLI sends the request to the appropriate transaction service operation.
2. The service requests the required records from the storage component.
3. The storage component reads and deserializes the JSON records.
4. The service applies any requested filtering or sorting.
5. The CLI displays the resulting transactions.

### 4.4 Financial Reporting Workflow

When a user requests a financial report:

1. The CLI collects the report criteria, such as a month or date range.
2. The reporting service retrieves the relevant transaction records.
3. The service calculates income, expenses, net recorded balance, and category-wise spending.
4. The reporting service returns the calculated results.
5. The CLI formats and displays the report.

All report date ranges will include both the specified start date and end date.

### 4.5 Budget Checking and Recalculation Workflow

Budget calculations must reflect all successfully persisted changes to transaction records, including additions, updates, and deletions.

The budget service will calculate spending using the latest persisted transaction and budget records. Budget calculations will consider expense transactions only, excluding income transactions.

#### 4.5.1 Transaction Addition

After an expense transaction has been successfully saved:

1. The transaction service notifies the budget service that a transaction has been added.
2. The budget service retrieves the applicable overall and category-specific budgets.
3. It calculates the updated expense totals for the transaction's month, year, and category.
4. It determines whether any applicable budget has reached or exceeded its spending limit.
5. It returns the resulting budget status or warning.

Adding an income transaction does not affect budget spending calculations.

#### 4.5.2 Transaction Update

After a transaction has been successfully updated, the budget service must recalculate every affected budget.

The transaction service must retain the original transaction details before applying the update so that the previously affected budget periods and categories can be identified.

The recalculation must account for changes to:

- Transaction type.
- Transaction amount.
- Transaction category.
- Transaction date.

For example, changing an expense category or date may affect both the previously applicable budget and the newly applicable budget.

If a transaction changes from an expense to income, its previous expense contribution must be removed from the applicable budget calculations.

If a transaction changes from income to expense, its amount must be included in the newly applicable budget calculations.

Both overall and category-specific budgets must be recalculated wherever applicable.

#### 4.5.3 Transaction Deletion

After an expense transaction has been successfully deleted:

1. The transaction service notifies the budget service that a transaction has been deleted.
2. The budget service identifies the previously affected month, year, and category.
3. It retrieves the latest persisted transaction records.
4. It recalculates the affected overall and category-specific spending totals.
5. It determines the updated budget status.

Deleting an income transaction does not affect budget spending calculations.

#### 4.5.4 Budget Summary

When the user requests a budget summary:

1. The budget service obtains the applicable budget records and expense transactions through the persistence layer's synchronized in-memory collections. These collections must reflect all successfully persisted modifications.
2. It calculates overall and category-specific spending.
3. It calculates the remaining budget amount.
4. It checks whether spending has reached or exceeded the applicable budget limits.
5. It returns the calculated results and budget status to the presentation layer.

Budget calculations must use expense transactions belonging to the selected calendar month and year. Category-specific budgets must include only expenses belonging to their associated category.

#### 4.5.5 Calculation Failure Handling

If a transaction has been successfully saved, updated, or deleted but subsequent budget calculation fails, the application must still report that the transaction operation was completed successfully.

The application must separately inform the user that the budget status could not be calculated.

A budget calculation failure must not incorrectly reverse or report failure for an already completed transaction operation.

#### 4.5.6 Budget Calculation Principles

1. Only expense transactions contribute to budget spending.
2. Income transactions must not contribute to budget utilization.
3. Overall budgets include all applicable expenses within their reporting period.
4. Category-specific budgets include only expenses belonging to their specified category.
5. Transaction additions, updates, and deletions must be reflected in affected budget calculations.
6. Budget summaries must use the latest successfully persisted records.
7. Budget notifications must be displayed when applicable spending reaches or exceeds the budget limit.

### 4.6 Error Handling and Component Communication

Components must communicate failures through appropriate exceptions or structured operation results.

The application will handle the following situations:

- Invalid user input.
- Invalid transaction or budget data.
- Missing JSON files.
- Corrupted or unreadable JSON files.
- File permission and storage errors.
- Requests for records that do not exist.

A failed storage operation must not be reported as a successful transaction or budget modification. Existing data must be protected against accidental overwriting or corruption.

### 4.7 Data Flow Principles

The following principles will guide component interactions:

1. User input enters the application through the CLI.
2. Business rules are implemented in the service layer.
3. Domain entities represent application data.
4. Persistent data is accessed through the storage layer.
5. Services coordinate operations involving multiple components.
6. Components return results to their callers rather than directly controlling unrelated components.
7. Errors must be handled without falsely reporting successful operations.

## 5. Data Storage Architecture

### 5.1 Storage Strategy

The application will use local JSON files as its primary persistent storage mechanism.

Two separate files will store the application's financial records:

- `data/transactions.json`: Stores income and expense transactions.
- `data/budgets.json`: Stores overall and category-specific budgets.

CSV files will be generated separately when the user requests transaction exports.

### 5.2 Transaction Data Structure

Each transaction record will contain the following fields:

| Field | Data Type | Description |
| --- | --- | --- |
| transaction_id | Integer | Unique transaction identifier |
| transaction_type | String | `income` or `expense` |
| amount | Decimal string | Positive monetary amount |
| category | String | Predefined transaction category |
| date | String | Transaction date in YYYY-MM-DD format |
| description | String | Optional transaction description |

Amounts will be represented as decimal strings in JSON to preserve their decimal representation.
The description is optional. If the user does not provide a description, it must be stored as an empty string ("") rather than null.

### 5.3 Budget Data Structure

Each budget record will contain the following fields:

| Field | Data Type | Description |
| --- | --- | --- |
| budget_id | Integer | Unique budget identifier |
| budget_type | String | `overall` or `category` |
| amount | Decimal string | Positive budget limit |
| month | Integer | Budget month, from 1 to 12 |
| year | Integer | Four-digit budget year |
| category | String or null | Required for category budgets; null for overall budgets |

An overall budget applies to all expenses within a specified month and year.

A category budget applies only to expenses belonging to its specified category.

### 5.4 Serialization and Deserialization

The persistence layer will handle the conversion between JSON-compatible data and the application's domain objects.

**Serialization:** Converts Transaction and Budget domain objects into JSON-compatible representations for storage.

**Deserialization:** Converts stored JSON records into corresponding Transaction and Budget domain objects.

The application will use Python's standard `json` module for JSON processing.

Monetary values will be converted to and from Python's `Decimal` type without introducing binary floating-point calculations.

The persistence layer will be responsible for constructing domain objects from validated stored records. Therefore, storage modules may depend on their corresponding domain model modules.

Domain models must remain independent of storage modules. This dependency direction prevents circular imports and maintains separation of responsibilities.

### 5.5 Data Integrity and File Safety

The storage layer will implement the following safeguards:

#### 5.5.1 Missing Data Files

If a required JSON data file does not exist, the application will initialize it with an empty JSON list.

#### 5.5.2 Corrupted Data Files

If a JSON file contains invalid or unreadable data:

- The storage layer will detect the error.
- The application will report the problem.
- The original file will not be automatically overwritten.
- Recovery must be handled without silently discarding existing records.

#### 5.5.3 Atomic Write Operations

The application will use a temporary-file strategy when updating JSON data to reduce the risk of data corruption during write operations.

The atomic write procedure will follow these steps:

1. **Create a temporary file:** Create a temporary file in the same directory as the original JSON file.
2. **Write updated data:** Write the complete updated JSON content into the temporary file.
3. **Flush and close:** Flush the written data and close the temporary file to ensure the write operation has completed before replacement.
4. **Replace the original file:** Use Python's `os.replace()` function to replace the original JSON file with the temporary file.
5. **Clean up on failure:** If an error occurs during the process, remove any leftover temporary file without deleting or corrupting the original file.

Using a temporary file in the same directory helps ensure that the replacement operation occurs on the same filesystem. This approach reduces the risk of leaving the original file partially written.

However, atomic replacement does not guarantee protection against every possible failure, such as hardware failure or sudden power loss.

#### 5.5.4 Data Validation

Stored records will be validated when loaded to ensure that they conform to the expected transaction and budget structures.

### 5.6 CSV Export

CSV will be used as an export format for transaction records.

The exported transaction file will contain the following columns:

- `transaction_id`
- `transaction_type`
- `amount`
- `category`
- `date`
- `description`

CSV exports will not modify or replace the original JSON data files.

1. The user chooses the destination path and filename for the exported CSV file.
2. If a file with that name already exists, the application must ask for confirmation before overwriting it. It must never silently overwrite an existing file.

### 5.7 Storage Design Principles

1. JSON files are the primary persistent storage mechanism.
2. Transactions and budgets are stored separately.
3. Monetary values use `Decimal` internally and decimal strings in JSON.
4. Each record has a unique identifier.
5. Missing files are initialized safely.
6. Corrupted data must be preserved rather than silently overwritten.
7. Temporary-file replacement is used for safer write operations.
8. Storage functionality remains isolated within the persistence layer.
9. CSV is reserved for transaction export.

## 6. Error Handling and Validation Architecture

### 6.1 Overview

The application will implement centralized business-rule validation and structured error handling across its architectural layers.

Validation will ensure that incoming and stored data conform to the application's requirements. Error handling will manage failures during application execution, data processing, and storage operations.

### 6.2 Validation Responsibilities

Validation responsibilities will be distributed across the appropriate layers.

#### 6.2.1 Presentation Layer Validation

The CLI layer will perform basic input handling and user-facing validation.

Examples:

- Detecting empty required input.
- Handling invalid numeric input.
- Requesting correctly formatted dates.
- Displaying understandable validation messages.

The CLI layer will not be the sole authority for enforcing business rules.

#### 6.2.2 Business Logic Layer Validation

The service layer will enforce the application's business rules before performing business operations or persisting data.

Examples include:

**Transaction Validation:**

- Transaction amounts must be positive.
- Monetary values must have no more than two decimal places.
- Transaction types must be either `income` or `expense`.
- Income transactions must use predefined income categories.
- Expense transactions must use predefined expense categories.
- Transaction dates must be valid calendar dates in YYYY-MM-DD format.

**Budget Validation:**

- Budget amounts must be positive.
- Monetary values must have no more than two decimal places.
- Budget types must be either `overall` or `category`.
- Only one overall budget may exist for a particular month and year.
- Category budgets must be unique for each category, month, and year.
- Category-specific budgets must use predefined expense categories only.
- Income categories must not be accepted for budget assignment.
- Budget months must be between 1 and 12.
- Budget years must be valid four-digit calendar years.
- Overall budgets must not be associated with a specific category, while category budgets must have a valid expense category.

These rules must be enforced in the business logic layer regardless of where the input originates. The CLI must not be the only layer responsible for validating financial information.

#### 6.2.3 Domain Model Validation

Domain models will enforce entity-level constraints to ensure that Transaction and Budget objects cannot be created with invalid fundamental values.

Examples include:

- Transaction amounts must be positive Decimal values with no more than two decimal places.
- Transaction types must be either `income` or `expense`.
- Transaction categories must be valid for their corresponding transaction types.
- Budget amounts must be positive Decimal values with no more than two decimal places.
- Budget types must be either `overall` or `category`.
- Budget months and years must satisfy the defined calendar constraints.
- Overall budgets must not contain a category, while category budgets must contain a valid expense category.

Cross-record business rules, such as preventing duplicate budgets, will remain the responsibility of the service layer because they require access to existing application records.

#### 6.2.4 Persistence Layer Validation

The persistence layer will validate data retrieved from JSON files.

It will detect:

- Invalid JSON syntax.
- Missing required fields.
- Unexpected data types.
- Invalid monetary representations.
- Records that do not conform to the expected data structure.

### 6.3 Error Categories

The application will handle the following error categories:

**Input Errors:** Occur when user-provided information is invalid or incomplete.

**Business Rule Errors:** Occur when an operation violates a defined application rule.

**Data Errors:** Occur when stored information is malformed, corrupted, or inconsistent with the expected structure.

**System Errors:** Occur because of operating-system, filesystem, permission, or other unexpected runtime failures.

### 6.4 Exception Handling Strategy

The application will use Python's exception-handling mechanism to communicate and manage failures.

A common application-specific exception base class may be introduced to organize application errors.

Proposed exception categories include:

- Validation errors.
- Transaction-not-found errors.
- Budget-not-found errors.
- Storage errors.
- Data-corruption errors.
- Data-write errors.

Specific exceptions will be raised where failures occur and handled at an appropriate layer.

The application will avoid broad exception handling that hides unexpected failures.

### 6.5 Error Propagation

Errors will be propagated between components when the originating component cannot resolve them appropriately.

For example, if the storage layer cannot save a transaction:

1. The storage layer detects the write failure.
2. It reports an appropriate storage error.
3. The transaction service ensures the operation is not reported as successful.
4. The CLI displays a user-friendly error message.

Low-level technical details may be recorded for debugging, while user-facing messages should remain understandable.

### 6.6 Data Safety During Errors

The application will follow these safeguards:

1. Failed write operations must not be reported as successful.
2. Existing financial records must not be silently discarded.
3. Corrupted JSON files must not be automatically replaced with empty files.
4. Invalid transaction and budget operations must be rejected before persistence.
5. Unexpected errors must not be silently ignored.
6. An unsuccessful operation must leave the application in a consistent state.

### 6.7 Error Handling Principles

1. Validate data at the appropriate architectural layer.
2. Enforce business rules within services.
3. Use meaningful exceptions for expected application failures.
4. Avoid unnecessary broad exception handling.
5. Separate technical error details from user-facing messages.
6. Preserve financial data when operations fail.
7. Never report a failed operation as successful.

## 7. Security, Reliability, and Quality Considerations

### 7.1 Security Considerations

The initial application is designed for a single local user and will not implement user authentication, authorization, cloud synchronization, or encryption.

Security considerations include:

- Relying on operating-system file permissions to restrict access to local application data.
- Avoiding unnecessary collection of sensitive personal information.
- Protecting stored records through safe file operations.
- Validating data loaded from local storage.
- Generating CSV exports only when explicitly requested by the user.

**Security limitation:** JSON files are stored in plain text and are not encrypted by the application. Users must protect access to their local computer and application data.

### 7.2 Reliability Considerations

The application will aim to maintain consistent behavior during normal operation and recover safely from expected failures.

Reliability measures include:

- Validating input before processing.
- Using safe JSON read and write operations.
- Applying temporary-file replacement during data updates.
- Detecting missing and corrupted data files.
- Handling filesystem and permission errors.
- Preventing failed operations from being reported as successful.

### 7.3 Financial Accuracy

Financial calculations must maintain decimal precision and follow consistent business rules.

The application will:

- Use Python's `Decimal` type for monetary calculations.
- Store monetary amounts with no more than two decimal places.
- Represent transaction amounts as positive values.
- Distinguish income and expenses using transaction types.
- Calculate net recorded balance as total income minus total expenses.
- Calculate budgets using expense transactions only.
- Include both start and end dates in report date-range calculations.
- Support Pakistani Rupees (PKR) as the only currency in the initial version.

### 7.4 Maintainability

The application will follow modular programming principles and clear separation of responsibilities.

Maintainability will be supported through:

- Meaningful package and module organization.
- Consistent naming conventions.
- Reusable functions and classes.
- Clear component interfaces.
- Appropriate exception handling.
- Documentation of important design decisions.

### 7.5 Testability

The architecture will support independent testing of individual components.

Testing will cover:

- Domain model validation.
- Transaction management operations.
- Budget management rules.
- Financial calculations.
- JSON serialization and persistence.
- Error handling and data integrity.
- CSV export functionality.

### 7.6 Performance and Scalability

The initial application will use JSON files as its primary persistent storage mechanism. The performance architecture will prioritize efficient data access, reduced unnecessary file operations, and accurate financial calculations.

#### 7.6.1 Performance Requirements

The application architecture will be designed to support the following performance targets defined in the Software Requirements Specification:

- Application startup and main menu display within 2 seconds under normal operating conditions.
- Common transaction operations must complete within 2 seconds when processing up to 10,000 records on the agreed test computer.
- Financial summaries must be generated within 3 seconds when processing up to 10,000 records on the agreed test computer.
- Memory and processing resources must be used efficiently.
- Unnecessary repeated reading and writing of financial records must be avoided.

These targets will be verified through performance testing using the agreed test environment and representative financial datasets.

#### 7.6.2 In-Memory Data Management

To reduce unnecessary filesystem operations, the persistence layer will load and validate transaction and budget records during application startup.

The loaded records will be maintained in application-scoped in-memory collections for the duration of the application session.

The following principles will apply:

1. Transaction and budget records will be loaded from their respective JSON files during startup.
2. Read operations will use the current in-memory records instead of repeatedly reading the same JSON files.
3. Search, filtering, financial reporting, and budget calculations will operate on the current in-memory data.
4. Services must access application data through the persistence layer rather than maintaining independent copies of financial records.
5. The in-memory records must remain synchronized with successfully persisted changes.

This approach reduces repeated disk access while allowing application services to work with the latest available application data.

#### 7.6.3 Efficient Write Operations

Financial record modifications must be persisted immediately to maintain data safety.

When a transaction or budget is added, updated, or deleted:

1. The relevant service requests the corresponding storage operation.
2. The persistence layer prepares the updated record collection.
3. The updated collection is serialized into JSON-compatible data.
4. The temporary-file and atomic-replacement strategy described in Section 5.5.3 is used to persist the changes.
5. The in-memory collection is updated only after the storage operation succeeds.

If persistence fails, the previous in-memory state must remain unchanged, and the application must report an appropriate error.

The application must avoid unnecessary file writes during read-only operations, including viewing transactions, searching, filtering, and generating financial reports.

Only the JSON file affected by a successful modification should be rewritten.

#### 7.6.4 Startup Performance

Application startup includes data-file initialization, loading, deserialization, and validation.

The startup process must initialize the required application components efficiently so that the main menu can be displayed within the performance target defined in NFR-12.

Unexpected data or storage errors must be handled appropriately without silently discarding existing financial records.

#### 7.6.5 Scalability Considerations

JSON storage is considered suitable for the initial single-user application and its expected workload.

The architecture will isolate persistence functionality from business logic so that the storage implementation can be optimized or replaced in future versions.

If performance testing demonstrates that JSON storage can no longer satisfy the defined requirements, alternative storage technologies such as SQLite may be considered in a future version.

Such a change must preserve the existing business rules and the interfaces used by application services.

#### 7.6.6 Performance Design Principles

1. Load and validate application records during startup.
2. Maintain a single application-scoped in-memory representation of transaction and budget records.
3. Avoid unnecessary repeated JSON reads.
4. Persist successful data modifications immediately.
5. Avoid unnecessary JSON writes during read-only operations.
6. Update in-memory records only after successful persistence.
7. Use efficient filtering and aggregation for financial calculations.
8. Verify performance targets using datasets of up to 10,000 records.
9. Prioritize financial accuracy and data integrity alongside performance.

### 7.7 Quality Attributes

The architecture prioritizes the following software quality attributes:

1. **Correctness:** Financial calculations and business rules must produce accurate results.
2. **Reliability:** Expected failures must be handled without unnecessary data loss.
3. **Maintainability:** Components should be understandable and independently modifiable.
4. **Testability:** Individual modules should be independently testable.
5. **Usability:** The CLI should provide clear menus, instructions, and error messages.
6. **Portability:** The application should operate within its specified Windows environment.

## 8. Architecture Diagrams

### 8.1 High-Level System Architecture

The following diagram represents the major architectural layers and their relationships.

```mermaid
flowchart TD
    U["User"] --> CLI["Presentation Layer - CLI"]
    CLI --> S["Business Logic Layer - Services"]

    S --> TS["Transaction Service"]
    S --> BS["Budget Service"]
    S --> RS["Financial Reporting Service"]
    S --> ES["CSV Export Service"]

    S --> M["Domain Model Layer - Transaction and Budget"]
    S --> ST["Persistence Layer - JSON Storage"]

    ST --> M
    ST --> TJ["data/transactions.json"]
    ST --> BJ["data/budgets.json"]

    CLI -.-> UTIL["Utility Layer - Shared Helpers"]
    S -.-> UTIL
    ST -.-> UTIL
```

### 8.2 Component Interaction Diagram

The following diagram illustrates the relationships between the application's Python packages and their main components.

```mermaid
flowchart TD
    MAIN["main.py"] --> CLI["cli/"]

    CLI --> TS["Transaction Service"]
    CLI --> BS["Budget Service"]
    CLI --> RS["Reporting Service"]
    CLI --> ES["CSV Export Service"]

    TS --> TM["Transaction Model"]
    BS --> BM["Budget Model"]
    RS --> TM
    RS --> BM

    TS --> BS

    TS --> STORAGE["storage/"]
    BS --> STORAGE
    RS --> STORAGE
    ES --> STORAGE

    STORAGE --> TM
    STORAGE --> BM

    STORAGE --> TJ["transactions.json"]
    STORAGE --> BJ["budgets.json"]

    CLI -.-> UTIL["utils/"]
    TS -.-> UTIL
    BS -.-> UTIL
    RS -.-> UTIL
    ES -.-> UTIL
    STORAGE -.-> UTIL
```

### 8.3 Add Expense Sequence Diagram

The following sequence diagram describes the interactions that occur when a user adds an expense.

```mermaid
sequenceDiagram
    actor User
    participant CLI
    participant TS as Transaction Service
    participant TM as Transaction Model
    participant ST as Storage
    participant BS as Budget Service

    User->>CLI: Enter expense details
    CLI->>TS: add_expense(details)
    TS->>TS: Validate business rules
    TS->>TM: Create Transaction
    TM-->>TS: Transaction object
    TS->>ST: Save transaction
    ST->>ST: Write JSON safely
    ST-->>TS: Save successful
    TS->>BS: Check applicable budgets
    BS->>ST: Retrieve budgets and expenses
    ST-->>BS: Return stored records
    BS-->>TS: Return budget status
    TS-->>CLI: Return operation result
    CLI-->>User: Display success and warnings
```

### 8.4 Diagram Design Principles

1. High-level diagrams will represent the overall system structure.
2. Component diagrams will show relationships between application modules.
3. Sequence diagrams will illustrate the order of component interactions.
4. Diagrams must remain consistent with the documented architecture.
5. Mermaid syntax will be used to maintain diagrams as editable text.
