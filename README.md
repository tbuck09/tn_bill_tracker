# Tennessee Bill Tracker

This script was written to assist with the All-in Chattanooga initiative of tracking bills moving through the Tennessee legislative chambers.

## Usage
### Tools
1. Python
2. Poetry (package manager)

### Steps
1. Download this repo and cd into the "bill_tracker" project directory.
2. Configure the Poetry virtual environment.
   1. `poetry install`
3. Rename the "example.env" file to ".env".
   1. Note: Most environment variables can be set as CLI arguments instead. `.env` file is helpful for more stable variables like `GENERAL_ASSEMBLY`.
   2. CLI arguments override environment variables.
4. Run the script, using CLI arguments as necessary.
   1. `poetry run python main.py -a 115 -b 28 -c house`
      1. `-a` General Assembly number
      2. `-b` Bill number
      3. `-c` Chamber ('house', 'h', 'senate', or 's' are valid options)
5. If this is the first time running the script, a new file which stores the bill status is written into the directory.
