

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

