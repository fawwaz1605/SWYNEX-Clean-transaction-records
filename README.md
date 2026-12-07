
# SWYNEX Technologies – Data Analytics Internship
## Task 01: Clean Transaction Records

### 1. Project Overview
This project focuses on cleaning and validating a retail sales transaction dataset using Python and Pandas.

### 2. Tools Used
- Python 3.13
- Pandas
- Visual Studio Code
- CSV files

### 3. Input Files
- retail-sales-raw.csv
- data-dictionary.xlsx
- validation-template.csv

### 4. Data Cleaning Steps
1. Loaded and inspected the raw dataset.
2. Identified and removed exact duplicate rows.
3. Identified invalid dates.
4. Identified missing unit prices.
5. Separated invalid records into quarantine.
6. Normalized category values.
7. Calculated sales amount.
8. Validated accepted records.

### 5. Dataset Summary
- Original records: 525
- Exact duplicate rows removed: 25
- Records after deduplication: 500
- Invalid dates: 10
- Missing unit prices: 8
- Accepted records: 483
- Quarantine records: 17

### 6. Output Files
- output/accepted_records.csv
- output/quarantine_records.csv
- output/step1_deduplicated.csv
- reports/data_quality_report.txt

### 7. Assumptions
- Exact duplicate rows are removed.
- Records with invalid dates or missing unit prices are quarantined.
- Returned transactions are excluded from sales amount.
- Category values are standardized.

### 8. Limitations
- Quarantined records are not automatically corrected.
- Invalid dates and missing prices require further investigation.
- Sales amount is calculated using quantity multiplied by unit price for non-returned transactions.

### 9. Execution
Run the following command from the project folder:

python cleaning.py

### 10. Validation
Three validation cases are documented in data/validation-template.csv.
