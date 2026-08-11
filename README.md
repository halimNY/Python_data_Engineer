# Python Data Engineering Learning Project

## Project summary

I created this project to practice the Python skills used in data engineering.
I started with core Python concepts and gradually worked with files, APIs,
pandas, ETL pipelines, performance, and Snowflake.

The repository contains small independent exercises as well as a configurable
CSV pipeline. Together, they show how data can be extracted from a source,
cleaned and transformed, saved in another format, or loaded into a database.

## What I built

| Area | What I practiced | Main files |
| --- | --- | --- |
| Python fundamentals | Data types, lists, dictionaries, sets, mutability, filtering, and exception handling | `data_types.py`, `data_structures`, `dictionnary.py`, `duplicate.py`, `mutability.py`, `lists_filter.py`, `exceptions.py` |
| File processing | Reading and writing CSV, JSON, and text files with `csv`, `json`, and `pathlib` | `csv_write.py`, `cvs_read.py`, `json_write.py`, `json.read.py`, `txt_write.py`, `convert_csv_to_json.py` |
| Data transformation | Converting data types, normalizing country names, filtering missing values, and organizing reusable transformation functions | `main.py`, `utils/transform.py`, `idempotent.py`, `non-idempotent.py` |
| ETL pipeline | Extracting CSV rows, transforming amounts, and loading cleaned results using configuration from JSON | `pipeline.py`, `config.json` |
| pandas | Creating DataFrames, handling missing values, changing column types, grouping data, and calculating aggregates | `pandas_demo.py`, `panda_clean.py` |
| APIs | Sending HTTP requests, parsing JSON responses, selecting fields, checking response errors, and retrying failed requests | `api_demo.py`, `retry_api.py` |
| Performance | Comparing Python loops with pandas vectorized operations and exploring multiprocessing | `performance_demo.py` |
| Snowflake | Connecting securely, creating tables, inserting sample rows, querying data, and exporting query results | `snowflake_setup_data.py`, `test_evn.py` |

## What I learned

Through this project, I learned how to:

- Use Python collections to represent and transform structured data.
- Read and write common data-engineering formats such as CSV, JSON, and text.
- Use `pathlib` to build clearer and more reliable file paths.
- Separate an ETL workflow into extract, transform, and load stages.
- Convert string values to numeric types and handle null or missing values.
- Use pandas to clean, group, and aggregate tabular data.
- Use vectorized pandas operations instead of slow row-by-row loops when possible.
- Call REST APIs, parse JSON responses, detect HTTP failures, and retry requests.
- Understand why idempotent processing matters when a pipeline runs more than once.
- Connect Python to Snowflake and execute SQL through a database cursor.
- Keep database credentials outside source code with environment variables and a
  local `.env` file.
- Manage dependencies with a virtual environment and `requirements.txt`.
- Use Git and GitHub while excluding credentials, caches, and virtual
  environments from version control.

## Project structure

```text
python-data-engineer/
├── config.json          # Input and output settings for the CSV pipeline
├── data/
│   ├── raw/             # Source and sample data
│   └── processed/       # Cleaned pipeline output
├── src/                 # Python exercises and pipeline code
│   └── utils/           # Reusable transformation functions
├── .env.example         # Required Snowflake variables without secret values
├── .gitignore           # Files that must not be committed
└── requirements.txt     # Python dependencies
```

## Setup

Create and activate a virtual environment, then install the dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Running examples

Run commands from the project root.

### CSV pipeline

```bash
python src/pipeline.py
```

The pipeline reads the paths in `config.json`, extracts CSV records, removes
rows with missing amounts, converts valid amounts to numbers, and writes the
result to `data/processed/cleaned_data.csv`.

### API examples

```bash
python src/api_demo.py
python src/retry_api.py
```

These examples require an internet connection.

### pandas examples

```bash
python src/pandas_demo.py
python src/panda_clean.py
```

The first script generates sample CSV data. The second script cleans and
aggregates that data.

### Snowflake example

Copy the environment template and add your own Snowflake connection values:

```bash
cp .env.example .env
python src/test_evn.py
python src/snowflake_setup_data.py
```

The `.env` file is ignored by Git and must never be committed. The Snowflake
setup script creates tables and inserts sample rows, so running it repeatedly
can insert duplicate records.

## Next steps

This is an active learning project. My next improvements are to add automated
tests, strengthen validation and error handling, make every transformation
fully idempotent, use context managers for database resources, and package the
pipeline so it can run reliably from any working directory.
