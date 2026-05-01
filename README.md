# Musical Scale Generator

A Python-based CLI tool that generates musical scales (Major and Minor) based on a given root note. It provides the output in both Standard (C, D, E...) and Solfege Notation (Do, Re, Mi...).

The tool handles complex music theory logic, including double sharps (x) and double flats (bb), by calculating pitch distances from a reference set of natural notes.

## Features

- **Enharmonic Correctness:** The algorithm ensures that each letter of the musical alphabet is used exactly once in a seven-note scale.

- **Accidental Support:** Correctly identifies and applies natural, sharp, flat, double-sharp, and double-flat symbols.

- **Bilingual Output:** Support for both standard Western notation and Solfege naming conventions.

- **Flexible Input:** Supports case-insensitive input (e.g., eb major, Eb MAJOR, and eB Major are all valid).

## Tech Stack

- **Language:** Python 3.x

- **Modules:** Built-in functions only (No external dependencies)

## Installation

Since this project uses only the Python Standard Library, no heavy installation is required.

**Clone the repository:**

```Bash
git clone https://github.com/NadiaFathi/musical-scale-generator.git
```

**Navigate to the directory:**

```Bash
cd musical-scale-generator
```

## Project Structure

Because this is a lightweight utility, the project follows a flat structure for maximum simplicity:

```text
musical_scale_generator/
├── main.py          # Contains scale logic, solfege mapping, and CLI
└── README.md        # Project documentation
```

## Usage

Run the script using Python and enter the root note followed by the scale type (Major or Minor).

Once started, the program will prompt you for input directly in the terminal.

```bash
python main.py
```

**Example Input:**

```text
Enter scale in standard notation: Eb Major
```

**Example Output:**

```text
Standard: ['Eb', 'F', 'G', 'Ab', 'Bb', 'C', 'D']
Solfege: ['Mib', 'Fa', 'Sol', 'Lab', 'Sib', 'Do', 'Re']
```

## Future Improvements

- [ ] **Automated Unit Testing:** Implement a testing suite using the `unittest` library to verify the mathematical accuracy of the scale generation across all 12 keys.

- [ ] **Graphical User Interface (GUI):** Transition from a terminal-based interface to a desktop application using `Tkinter`.

- [ ] **Input Validation:** Add validation logic to catch and handle invalid inputs (e.g., non-existent notes like "H" or unsupported scale types) to prevent the program from crashing.