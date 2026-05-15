To execute the 02_rna_transcription module from the specified GitHub repository, you must execute it as a module (-m) from the src root directory. This satisfies Python's package structure and ensures internal imports resolve successfully. [1] 
## Step 1: Clone the Repository
Open your terminal and clone the repository to your machine, then move into the project folder: [1] 

git clone https://github.com
cd rosalind_stronghold

## Step 2: Navigate to the src Directory
You must run the execution command from the src folder because it acts as the parent package directory for the challenge modules:

cd src

## Step 3: Execute via the Module Flag
Run the application directory using the -m flag. Do not reference the individual __main__.py file directly:

python -m 02_rna_transcription

## Alternatives & Project Requirements

* Data Input: The project directory includes a data subfolder. If the script requires a data input file, ensure you have your Rosalind dataset file saved in that location before executing.
* Python Version: Make sure you are using Python 3. If python defaults to an older version on your system, replace the execution command with python3 -m 02_rna_transcription. [2] 
* 

If you encounter an error when passing input files to the script, tell me the exact error message or the contents of __main__.py so I can help adjust the arguments.

[1] [https://github.com](https://github.com/orgs/community/discussions/67762)
[2] [https://stackoverflow.com](https://stackoverflow.com/questions/69210011/how-can-i-run-that-python-script-i-downloaded-from-github)

