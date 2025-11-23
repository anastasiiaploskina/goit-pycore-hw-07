
# **Personal Assistant — Address Book CLI Application**

This project is a command-line personal assistant that manages contacts, phone numbers, birthdays, and provides helpful UI elements such as formatted contact lists and dynamic help messages.

It uses object-oriented design, decorators for error handling, and modular architecture to separate logic into clearly structured components.

---

# **Table of Contents**

* [Features](#features)
* [Project Structure](#project-structure)
* [Core Modules](#core-modules)

  * [classes.py](#classespy)
  * [constants.py](#constantspy)
  * [decorators.py](#decoratorspy)
  * [handlers.py](#handlerspy)
  * [main.py](#mainpy)
* [Supported Commands](#supported-commands)
* [Birthdays Feature](#birthdays-feature)
* [Installation](#installation)
* [Usage](#usage)
* [Python Version](#python-version)

---

# **Features**

### ✔ Contact management

Add, edit, delete, and list contacts.

### ✔ Multiple phone numbers per contact

Each contact can store several phone numbers.

### ✔ Phone number validation

Phone numbers must contain exactly **10 digits**, otherwise an error is raised.

### ✔ Birthday support

Add birthdays, check specific birthdays, and list upcoming birthdays.

### ✔ User-friendly error handling

Implemented via a custom decorator.

### ✔ Pretty boxed output

Contact lists and help messages are displayed in formatted ASCII-blocks.

### ✔ Modular design

All logic is separated across `classes`, `handlers`, and `decorators`.

---

# **Project Structure**

| File             | Purpose                                                         |
| ---------------- | --------------------------------------------------------------- |
| `.gitignore`     | Ignored files (virtual environment, cache)                      |
| `classes.py`     | Core OOP entities: `Record`, `AddressBook`, `Phone`, `Birthday` |
| `constants.py`   | Config values (widths, command registry, date format)           |
| `decorators.py`  | Error-handling decorator                                        |
| `handlers.py`    | Logic for each command                                          |
| `main.py`        | CLI entry point                                                 |
| `pyproject.toml` | Project metadata                                                |

---

# **Core Modules**

## **classes.py**


This module contains all object-oriented building blocks of the assistant.

### **Field**

Base class that stores a value.

### **Name**

Inherits from `Field`. Represents the contact name.

### **Phone**

Inherits from `Field`, performs validation:

```
Must match: ^\d{10}$
```

### **Birthday**

Stored as a Python `datetime` object.
Format: `DD.MM.YYYY`.

### **Record**

Represents a contact:

* Name
* List of phone numbers
* Optional birthday

Methods include:

* `add_phone()`
* `remove_phone()`
* `edit_phone()`
* `find_phone()`
* `add_birthday()`

### **AddressBook**

Inherits from `UserDict`.

Supports:

* Adding and removing records
* Finding records
* Getting upcoming birthdays (within N days)
* Handling leap-year birthday edge cases

---

## **constants.py**


Defines configuration constants:

* `DATE_FORMAT = "%d.%m.%Y"`
* Output box widths
* `COMMAND_REGISTRY` for dynamic help generation
* Mapping of commands → examples → descriptions

Used throughout the application.

---

## **decorators.py**


Defines the `@input_error` decorator which cleanly handles:

* `ValueError`
* `KeyError`
* `IndexError`

This keeps functions clean and prevents repetitive try/except logic.

---

## **handlers.py**


Contains all user-facing command handlers.

### Includes functionality for:

* Parsing input (`parse_input`)
* Adding contacts (`add_contact`)
* Changing phone numbers (`change_number`)
* Displaying a phone number (`show_phone`)
* Showing all contacts (`show_all_contacts`)
* Adding a birthday (`add_birthday`)
* Showing a birthday (`show_birthday`)
* Listing upcoming birthdays (`birthdays`)
* Creating help box dynamically (`get_help`)

Uses constants from `constants.py` and models from `classes.py`.

---

## **main.py**


This is the executable entry point.

### Flow:

1. Creates an empty `AddressBook`
2. Prints welcome message
3. Enters a command-processing loop
4. Matches each command with a function in `handlers.py`

### Supported commands include:

```
hello
add
change
phone
all
add-birthday
show-birthday
birthdays
help
close / exit
```

Incorrect commands return: **"Invalid command."**

---

# **Supported Commands**

| Command                      | Example                             | Description                               |
| ---------------------------- | ----------------------------------- | ----------------------------------------- |
| `hello`                      | `hello`                             | Greeting                                  |
| `add <NAME> <PHONE>`         | `add John 1234567890`               | Adds a phone to a new or existing contact |
| `change <NAME> <OLD> <NEW>`  | `change John 1234567890 0987654321` | Edits a phone                             |
| `phone <NAME>`               | `phone John`                        | Shows all info for a contact              |
| `all`                        | `all`                               | Shows all contacts                        |
| `add-birthday <NAME> <DATE>` | `add-birthday John 24.02.1990`      | Adds a birthday                           |
| `show-birthday <NAME>`       | `show-birthday John`                | Returns birthday                          |
| `birthdays <DAYS>`           | `birthdays 7`                       | Lists upcoming birthdays                  |
| `help`                       | `help`                              | Shows all commands in a pretty box        |
| `close` / `exit`             | —                                   | Exits the assistant                       |

---

# **Birthdays Feature**

* Birthdays are stored as `datetime` objects.
* The assistant can list all upcoming birthdays in a user-defined range (default 7 days).
* Weekend birthdays automatically move to Monday.
* Dates follow format: `DD.MM.YYYY`.

---

# **Installation**

Clone the repository or unzip the project:

```bash
git clone <repo-url>
cd project-folder
```

No external dependencies are required.

---

# **Usage**

Run:

```bash
python main.py
```

You will enter the interactive command loop.

---

# **Python Version**

According to **pyproject.toml** ():

```
requires-python = ">=3.12"
```

