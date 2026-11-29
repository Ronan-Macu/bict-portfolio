

\# Research Log — IT Asset Manager



This document records technical research and decisions made during the project.



\## Entry 1 — Project Setup



\*\*Date:\*\* 19 November 2026



\### What I investigated

\- 



\### What I learned

\- 



\### How this affects the project

\- 



\### Questions to investigate later

\- 

## Entry 2 — First Working Version (v0.1)

**Date:** 27 November 2026

### What I built

A basic, command-line IT Asset Manager using Python.

The application currently supports:

- Registering new devices.
- Viewing device search results by asset ID.
- Preventing duplicate asset IDs.
- Displaying an interactive menu.
- Repeating operations until the user exits.

### Python concepts applied

- Variables and data types.
- Lists and dictionaries.
- Dictionary access and modification.
- `for` and `while` loops.
- Conditional statements (`if`, `elif`, `else`).
- Functions, parameters and return values.
- User input with `input()`.
- List methods (`append()`).
- Controlling program execution with `return` and `break`.

### Design decisions

- Each device is represented by a dictionary.
- Multiple devices are stored in a list.
- Asset IDs must be unique.
- Newly registered devices receive a default security status of `Unknown`.
- Device security status is manually assigned, not automatically verified.

### Current limitations

- Device records exist only in memory and disappear when the program closes.
- There is no permanent database storage yet.
- There are no user accounts or role-based permissions.
- Device information cannot yet be updated or deleted.

### Next development milestone

Introduce SQLite to store device records permanently and retrieve them when the application starts.


## Entry 3 — SQLite Integration (v0.2)

**Date:** 29 November 2026

### What I implemented

Integrated SQLite into the IT Asset Manager to provide permanent device storage.

The application now supports:

- Creating a database and devices table.
- Registering devices directly into SQLite.
- Searching for devices using SQL queries.
- Retrieving stored device information.
- Preventing duplicate asset IDs through a primary key.
- Handling duplicate registration errors using try and except.
- Maintaining device records between application sessions.

### Python and SQL concepts applied

- SQLite database connections.
- SQL CREATE TABLE, INSERT and SELECT statements.
- SQL WHERE clauses.
- Parameterised SQL queries.
- Primary keys and database constraints.
- SQLite commits and connection closing.
- Python exception handling.

### Design improvements

- SQLite is now the application's permanent data store.
- The temporary in-memory device list has been removed.
- Newly registered devices receive a default security status of Unknown.
- Duplicate asset IDs are rejected without crashing the application.

### Current limitations

- Device records contain only asset ID, device type and security status.
- Device information cannot yet be updated or deleted.
- There are no user accounts or role-based permissions.

### Next development milestone

Expand device management to support viewing all registered devices and updating existing device information.

## Entry 4 — View All Registered Devices (v0.3)

**Date:** 29 November 2026

### What I implemented

Expanded the IT Asset Manager to display all registered devices stored in the SQLite database.

The application now supports:

- Registering new devices.
- Searching for an individual device using its asset ID.
- Viewing all registered devices.
- Retrieving multiple database records using `fetchall()`.
- Displaying device information through a command-line menu.

### Python and SQL concepts applied

- SQL SELECT statements.
- SQLite `fetchall()`.
- Iterating over database records using `for` loops.
- Accessing tuple elements using indexes.
- Connecting database functions to menu options.

### Development progress

The application now supports basic device registration, searching and inventory viewing, with records persisting between sessions.

### Next development milestone

Implement the ability to update existing device information using SQL UPDATE statements.

## Entry 5 — Device Updates and Input Validation (v0.4)

**Date:** 29 November 2026

### What I implemented

Expanded the IT Asset Manager to support updating the security status of registered devices.

The application now supports:

- Updating a device's security status using its asset ID.
- Validating security status input against three permitted values.
- Rejecting invalid security statuses.
- Detecting when an asset ID does not exist.
- Confirming whether an update successfully changed a database record.

### Python and SQL concepts applied

- SQL UPDATE statements.
- SQL WHERE clauses.
- Python lists for storing permitted values.
- Membership testing using the `in` operator.
- Nested if statements.
- Function return values.
- SQLite's `changes()` function.
- Conditional handling of successful and unsuccessful updates.

### Design improvements

- Security statuses are restricted to Secure, Needs attention and Unknown.
- The application no longer reports a successful update when no matching device exists.
- Database updates are committed to permanent storage.

### Current limitations

- Only security status can be updated.
- Device operating systems, assigned employees and last update dates are not yet recorded.
- There are no user accounts or role-based permissions.
- Device deletion is not yet implemented.

### Next development milestone

Expand device records to include operating systems, assigned employees and last update dates, while improving input validation and error handling.

## Entry 6 — Expanded Device Records (v0.5)

**Date:** 29 November 2026

### What I implemented

Expanded the device database from three fields to six.

The application now records:

- Asset ID
- Device type
- Security status
- Operating system
- Assigned employee
- Last update date

### Python and SQL concepts applied

- SQLite ALTER TABLE statements.
- PRAGMA table_info() for inspecting database structure.
- Conditional database migrations.
- Expanded parameterised INSERT statements.
- Retrieving additional database columns.
- Working with NULL values in existing records.

### Design improvements

- Existing device records were preserved during the database migration.
- New devices receive a default security status of Unknown.
- Registration, searching and inventory viewing support all six fields.
- Dates are stored using the YYYY-MM-DD format.

### Next development milestone

Improve date and input validation, and allow existing device records to be updated with the expanded information.