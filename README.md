# Python Data Engineer Practice

Small Python examples for working with CSV, JSON, APIs, pandas, data pipelines,
and Snowflake.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run the CSV pipeline

From the project root:

```bash
python src/pipeline.py
```

## Snowflake setup

Copy `.env.example` to `.env` and replace the placeholder values with your
Snowflake connection details. The `.env` file is ignored by Git and must not be
committed.

```bash
cp .env.example .env
python src/snowflake_setup_data.py
```

The Snowflake setup script creates tables and inserts sample rows, so rerunning
it can insert duplicate data.
