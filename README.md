# Data Analyst Internship - Task 1: Data Cleaning and Preprocessing

## Overview
This project demonstrates data cleaning and preprocessing on a raw dataset using Python and Pandas. The goal is to prepare a dataset for analysis by handling missing values, duplicates, and inconsistent formatting.

## Files
- `raw_data.csv`: The original dataset (Mall Customer Segmentation Data) with intentional errors introduced for demonstration (duplicates, nulls, format issues).
- `cleaning_script.py`: The Python script that performs the data cleaning.
- `cleaned_data.csv`: The processed, clean dataset ready for analysis.

## Prerequisites
- Python 3.x
- Pandas library (`pip install pandas`)

## Usage
1.  Ensure `raw_data.csv` is in the same directory.
2.  Run the cleaning script:
    ```bash
    python cleaning_script.py
    ```
3.  The script will generate `cleaned_data.csv` and print a summary of the cleaning process to the console.

## Cleaning Actions Taken
The script performs the following operations:
1.  **Duplicate Removal**: Identifies and drops fully duplicate rows.
2.  **Missing Value Handling**:
    - Fills missing `Annual Income (k$)` with the **median** value.
    - Fills missing `Gender` with the **mode** (most frequent value).
3.  **Standardization**:
    - Renames columns to `snake_case` (lowercase, underscore separated, special characters removed).
    - Standardizes text in the `Gender` column (title case, strips whitespace).
4.  **Data Type Validation**: Ensures `Age` is integer.

## Interview Questions & Answers
Here are brief answers to the interview questions related to this task:

1.  **What are missing values and how do you handle them?**
    Missing values are data points that are absent for a specific variable in an observation. They can be handled by:
    - **Deleting**: Dropping rows/columns with missing values (if they are few).
    - **Imputing**: Filling them with mean, median, mode, or a constant (like "Unknown").
    - **Predicting**: Using algorithms to estimate the missing values.

2.  **How do you treat duplicate records?**
    Duplicate records are identical rows that can skew analysis. I treat them by identifying them (e.g., using `duplicated()`) and removing them (e.g., using `drop_duplicates()`), keeping only one instance (usually the first or last).

3.  **Difference between dropna() and fillna() in Pandas?**
    - `dropna()`: Removes rows or columns that contain NaN values.
    - `fillna()`: Replaces NaN values with a specified value (mean, median, zero, etc.) or method (forward fill, backward fill).

4.  **What is outlier treatment and why is it important?**
    Outlier treatment involves identifying and handling extreme values that deviate significantly from the rest of the data. It's important because outliers can distort statistical measures (like mean) and model performance. They can be treated by removal, capping (winsorizing), or transformation.

5.  **Explain the process of standardizing data.**
    Standardizing data involves transforming it to have a mean of 0 and a standard deviation of 1. This is crucial for algorithms that are sensitive to the scale of data (like K-Means or SVM). It usually involves subtracting the mean and dividing by the standard deviation. *Note: In this specific cleaning task, "standardizing" referred to text formats (e.g., consistent casing), which is also a form of standardization.*

6.  **How do you handle inconsistent data formats (e.g., date/time)?**
    I parse them into a unified datetime object using functions like `pd.to_datetime()`, specifying the format if necessary (e.g., `%d-%m-%Y`). For text, I use string method standardizations (e.g., `.str.lower()`, `.str.strip()`).

7.  **What are common data cleaning challenges?**
    - Handling ambiguous missing values (e.g., placeholders like "999" or "?").
    - Dealing with inconsistent text entries (typos, different cases).
    - Merging data from multiple sources with different schemas.
    - scalability with very large datasets.

8.  **How can you check data quality?**
    - **Completeness**: Check for missing values (`isnull().sum()`).
    - **Consistency**: Check strictly defined categories or ranges.
    - **Accuracy**: Cross-reference with trusted sources if possible.
    - **Validity**: Ensure data types match expectations (e.g., age is numeric).

