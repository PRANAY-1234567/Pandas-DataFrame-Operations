# Pandas DataFrame Operations – Python

## 📌 Project Overview

This project focuses on learning and practising essential **Pandas operations** in Python using a sample employee dataset.

It covers DataFrame creation, data manipulation, statistical analysis, handling missing values, and data type conversion. The goal is to understand how Pandas can be used to clean, organize, analyze, and transform structured data.

## 🛠️ Technologies Used

- **Python** – Programming language
- **Pandas** – Data manipulation and analysis
- **Jupyter Notebook / VS Code** – Development environment

## 📂 Dataset Description

The project uses a sample employee dataset containing 10 employee records.

| Column | Description | Data Type |
|---|---|---|
| NAME | Employee name | Object |
| AGE | Employee age | Integer |
| SAL | Employee salary | Integer |
| DEPT | Employee department | Object |
| YOE | Years of experience | Integer |

## 📚 Topics Covered

### 1. DataFrame Creation
- Creating a DataFrame using Python dictionaries.
- Organizing data into rows and columns.

### 2. Adding New Columns
- `insert()` – Adding a column at a specific position.
- `assign()` – Creating one or multiple new columns.
- Direct column assignment – Adding calculated columns.

### 3. Descriptive Statistics
Using `describe()` to generate statistical summaries.

- `describe()` – Summary of numerical columns.
- `describe(include="number")` – Numerical column statistics.
- `describe(include="object")` – Categorical column statistics.
- `describe(include="all")` – Summary of all columns.

### 4. Renaming Columns
Using `rename()` to change existing column names.

### 5. Removing Columns and Rows
Using `drop()` to remove unwanted rows or columns.

### 6. Handling Missing Values

Practising different methods to identify and handle missing data.

- `isnull()` – Detect missing values.
- `notnull()` – Identify non-missing values.
- `fillna()` – Replace missing values.
- `ffill()` – Fill missing values using the previous valid value.
- `bfill()` – Fill missing values using the next valid value.
- `dropna()` – Remove rows containing missing values.

### 7. Data Inspection and Exploration

- `count()` – Count non-null values.
- `unique()` – Find unique values.
- `astype()` – Convert column data types.

## 💻 Sample Operations

**Increase employee salaries by ₹100:**

```python
x["Total"] = x["SAL"] + 100
```

**Convert salary into float:**

```python
x["SAL"].astype("float")
```

**Find unique salary values:**

```python
x["SAL"].unique()
```

**Check missing values:**

```python
x["SAL"].isnull()
```

## 🎯 Learning Objectives

Through this project, I practised:

- Creating and managing Pandas DataFrames.
- Adding, renaming, and deleting columns.
- Performing basic statistical analysis.
- Identifying and handling missing values.
- Converting data types.
- Exploring structured datasets.

## 🚀 How to Run

1. Clone this repository:

```bash
git clone <your-repository-link>
```

2. Navigate to the project directory:

```bash
cd <repository-name>
```

3. Install Pandas:

```bash
pip install pandas
```

4. Run the Python file:

```bash
python main.py
```

## 📈 Future Improvements

- Practise `groupby()` and aggregation.
- Learn `merge()`, `join()`, and `concat()`.
- Perform data filtering and sorting.
- Work with real-world datasets.
- Perform complete data cleaning and exploratory data analysis (EDA).

## 👨‍💻 Author

**Pranay Vishwanath Jadhao**

Aspiring Data Analyst | Python | SQL | Excel | Power BI

[LinkedIn](https://www.linkedin.com/in/pranayjadhao)
