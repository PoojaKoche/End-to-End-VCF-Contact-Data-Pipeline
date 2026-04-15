# End-to-End VCF Contact ETL Pipeline

## Overview
This project extracts contact data from VCARD (.vcf) files, transforms it into a structured format, and loads it into an Excel file for easy analysis and reporting.

## Tech Stack
- Python
- Pandas
- OpenPyXL

## Features
- Parse VCARD (.vcf) files
- Extract contact names and phone numbers
- Handle multiple phone numbers per contact
- Clean and structure raw data
- Export processed data to Excel

## Project Flow
VCF File → Python Parsing → Data Transformation → Excel Output

## How to Run

### 1. Install dependencies
pip install pandas openpyxl

### 2. Run the pipeline
python src/main.py

## Output
- Generates `contacts.xlsx` file in the output directory

## Learning Outcomes
- File handling and parsing in Python
- String processing and data cleaning
- Building a basic ETL pipeline
- Working with Pandas for data transformation

## Future Improvements
- Add email extraction support
- Load data into SQL Server / Azure
- Implement logging and error handling
- Automate pipeline scheduling