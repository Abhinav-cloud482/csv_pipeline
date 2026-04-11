# csv_pipeline

A streamlined Extract, Transform, Load (ETL) pipeline designed for cleaning and preprocessing raw CSV data. This project showcases modular data engineering practices using Python and Pandas.

## Key Features
- Intelligent Imputation : Handles missing values based on data types (Mean/Median for numerics, placeholders for strings).

- Data Sanitization : Trims whitespace, standardizes text, and removes duplicates.

- Temporal Validation : Converts and validates date formats, stripping invalid entries.

- Modular Design : Separates execution logic from transformation functions for easy scalability.

## Project Structure

```
├── main.py          # Entry point & pipeline orchestration
├── transform.py     # Reusable transformation logic
├── data.csv         # Raw input dataset
└── cleaned_data.csv # Final processed output
```

## The Workflow
1. Extract
Loads raw data into a Pandas DataFrame from local CSV sources.

2. Transform
The core logic resides in transform.py, performing the following :-

- Deduplication : Removes exact row matches.

- Missing Value Handling :-

   - Name : Defaults to "Unknown"

   - Email : Sets default placeholder

   - Age/Salary : Imputes via Mean/Median

   - Standardization : Trims text and casts join_date to standard datetime objects.

3. Load
Exports the processed, analysis-ready data to cleaned_data.csv.

## Getting Started
Prerequisites :-

- Python 3.x

- Pandas library

- Installation & Execution

- Clone this repository.

Install dependencies :-

```
pip install pandas
Place your raw file in the directory as data.csv.
```

Run the pipeline :-

```
python main.py
```

## Roadmap & Improvements
- Logging : Replace print statements with structured logging.

- CLI Support : Add argparse for dynamic input/output paths.

- Validation : Implement schema checks (Pydantic or Great Expectations).

- Unit Testing : Add pytest for transformation logic.

## License
Distributed under the MIT License. See LICENSE for more information.

## Author
Abhinav Dixit
