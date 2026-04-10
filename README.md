# csv_pipeline

A simple yet effective ETL (Extract, Transform, Load) pipeline built using Python and Pandas to clean and preprocess raw CSV data.

This project demonstrates how to structure a small data engineering workflow with reusable transformation logic.

# Features
✅ Removes duplicate records
✅ Handles missing values intelligently
✅ Cleans and standardizes text fields
✅ Converts and validates date columns
✅ Outputs a clean, analysis-ready dataset
✅ Modular and easy-to-extend pipeline
🧩 Project Structure
.
├── main.py          # Pipeline execution script
├── transform.py     # Data cleaning logic
├── data.csv         # Input dataset
├── cleaned_data.csv # Output dataset
⚙️ How It Works
1. Extract

Reads raw data from a CSV file.

2. Transform

Applies multiple cleaning steps:

Removes duplicates
Fills missing values:
name → "Unknown"
email → default placeholder
age → mean value
salary → median value
Converts join_date to datetime
Drops invalid/missing dates
Trims whitespace in text fields
3. Load

Saves the cleaned dataset to a new CSV file.

▶️ Usage
Install dependencies:
pip install pandas
Place your dataset as data.csv
Run the pipeline:
python main.py
Get cleaned output:
cleaned_data.csv
📌 Example Use Cases
Preparing datasets for analysis or ML models
Cleaning messy CSV exports
Learning ETL pipeline fundamentals
Building a base for scalable data workflows
🛠️ Future Improvements
Add logging instead of print statements
CLI arguments for dynamic file paths
Data validation & schema checks
Unit tests for transformation logic
Support for multiple file formats (Excel, JSON)
🤝 Contributing

Contributions, ideas, and improvements are welcome!
Feel free to open issues or submit pull requests.

📄 License

This project is open-source and available under the MIT License.
