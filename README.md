# Student Management System

A beginner-friendly Student Management System built with Python using
Object-Oriented Programming (OOP) concepts.

## Features

-   Create and display student information.
-   Support Undergraduate and Graduate students.
-   Calculate the average result from multiple marks.
-   Demonstrate inheritance and method overriding.
-   Demonstrate polymorphism.
-   Use a private email attribute to demonstrate encapsulation.
-   Accept different numbers of marks using `*args`.

## Project Structure

``` text
Student-Management-System/
└── student_management.py
```

## Classes

### 1. Student

The parent class contains these attributes:

-   `name`
-   `student_id`
-   `email`
-   `age`
-   `department`

Methods:

-   `display_info()` --- displays student information.
-   `calculate_result(*marks)` --- calculates the average of the given
    marks.
-   `get_student_type()` --- returns the student type.
-   `get_email()` --- returns the private email address.

### 2. UndergraduateStudent

Inherits from `Student`.

Additional attribute:

-   `semester`

It overrides `get_student_type()` and `display_info()`.

### 3. GraduateStudent

Inherits from `Student`.

Additional attribute:

-   `research_topic`

It overrides `get_student_type()` and `display_info()`.

## OOP Concepts Used

  -----------------------------------------------------------------------
  Concept                             Implementation
  ----------------------------------- -----------------------------------
  Class and Object                    `Student`, `UndergraduateStudent`,
                                      and `GraduateStudent` classes and
                                      their objects

  Attributes                          Student information such as name,
                                      ID, age, and department

  Methods                             `display_info()`,
                                      `calculate_result()`, and
                                      `get_student_type()`

  Inheritance                         Both student types inherit from
                                      `Student`

  Polymorphism                        The same `get_student_type()`
                                      method returns different results
                                      for different student objects

  Method Overriding                   Child classes redefine
                                      `get_student_type()` and
                                      `display_info()`

  Method Overloading                  `calculate_result(*marks)` accepts
                                      a variable number of marks

  Encapsulation                       The email is stored in the private
                                      attribute `__email`
  -----------------------------------------------------------------------

## Requirements

-   Python 3

No external Python packages are required.

## How to Run

1.  Clone or download this repository.
2.  Open the project folder in a terminal.
3.  Run the following command:

``` bash
python student_management.py
```

If your system uses `python3`, run:

``` bash
python3 student_management.py
```

## Sample Output

The program displays the information and calculated average result for
one undergraduate student and one graduate student.

## Author

Towfiqul Islam