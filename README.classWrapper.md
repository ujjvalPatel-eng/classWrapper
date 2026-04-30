# classWrapper.py

`classWrapper.py` is a simple interactive Python script that demonstrates object-oriented programming using inheritance and polymorphism.

## What it does

- Defines an `employee` base class with name, age, and salary.
- Defines a `manager` subclass that adds a department.
- Defines a `developer` subclass that adds a programming language.
- Provides a command-line menu to create and display objects.

## Features

- Create an `Employee` with a name, age, and salary
- Create a `Manager` with a name, age, and department
- Create a `Developer` with a name, age, and programming language
- Display the stored information for the chosen object type
- Uses `match` statements for menu control

## Requirements

- Python 3.10 or higher

## Usage

Run the script from the repository folder:

```bash
python classWrapper.py
```

Follow the prompts to:

1. Create an Employee
2. Create a Manager
3. Create a Developer
4. Display information for the selected type
5. Exit

## Notes

- The script keeps only one `employee`, one `manager`, and one `developer` in memory at a time.
- If a requested object has not been created yet, the display option will notify you.
- Salary for `manager` and `developer` objects is initialized to `0` in this version.
