📁 File\_hasher
===========

Overview
--------

File\_hasher is a simple Python script that calculates the hash of a given file using various algorithms. This tool can be used to verify the integrity of files or to identify identical files based on their hash value.

Key Features
------------

* Supports multiple hashing algorithms: MD5, SHA-1, SHA-224, SHA-256, SHA-384, and SHA-512
* Calculates the hash of a file and displays it in hexadecimal format
* Option to save the calculated hash value to a text file for future reference

How To Run
----------

1. Clone this repository to your local machine or download the source code as a ZIP file.
2. Make sure you have Python 3.x installed on your system.
3. Open a terminal/command prompt and navigate to the project directory.
4. Run `python Hasher.py <file_path>` to calculate the hash of a file, where `<file_path>` is the path to the target file.
5. To save the calculated hash value to a text file, use the `-o` or `--output` option followed by the desired output filename (e.g., `python Hasher.py <file_path> -o output.txt`).

Skills Demonstrated
-------------------

* Familiarity with Python scripting and its standard libraries
* Implementation of file hashing algorithms
* Command-line interface design and implementation

Folder Structure
----------------

📁 File\_hasher
┣ 📜 .gitignore
┗ 📄 Hasher.py