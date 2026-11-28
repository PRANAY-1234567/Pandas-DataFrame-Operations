# Pandas – DataFrame Operations

## 1. Introduction

Pandas is a Python library used for data manipulation, data analysis, and data cleaning.

It provides two main data structures:

1. **Series:** A one-dimensional labelled array that can store data.
2. **DataFrame:** A two-dimensional data structure consisting of rows and columns, similar to an Excel spreadsheet or SQL table.

### Importing Pandas

```python
import pandas as pd
```

Here, `pd` is an alias for the Pandas library. It allows us to use Pandas functions and methods without writing the full library name.

---

# 2. Creating a DataFrame

A DataFrame can be created using a dictionary containing lists.

### Code

```python
import pandas as pd

name = ["A", "B", "C", "D", "E", "F", "G", "H", "I", "J"]

age = [23, 56, 55, 34, 29, 67, 19, 18, 45, 77]

sal = [10000, 15000, 5000, 4000, 6000,
       7500, 8000, 9900, 35000, 66000]

dept = ["HR", "Tester", "Developer", "IT", "Analysis",
        "PowerBI", "Powerapps", "IT", "HR", "Devops"]

yop = [1, 5, 8, 3, 9, 11, 33, 31, 45, 2]

data = {
    "NAME": name,
    "AGE": age,
    "SAL": sal,
    "DEPT": dept,
    "YOE": yop
}

x = pd.DataFrame(data)

print(x)
```

### Explanation

- `name`, `age`, `sal`, `dept`, and `yop` are lists containing employee information.
- `data` is a dictionary where keys represent column names and values represent column data.
- `pd.DataFrame(data)` converts the dictionary into a DataFrame.
- `x` stores the created DataFrame.

**Important:** All lists must have the same number of elements when creating a DataFrame using this method.

---

# 3. DataFrame Methods

## 3.1 insert()

**Definition:**

The `insert()` method is used to add a new column at a specific position in an existing DataFrame.

### Syntax

```python
DataFrame.insert(loc, column, value)
```

**Parameters:**

- `loc`: Position where the new column should be inserted.
- `column`: Name of the new column.
- `value`: Values that should be inserted into the column.

### Example

```python
x.insert(4, "Location",
         ["P", "M", "N", "Y", "L",
          "K", "W", "S", "P", "T"])

print(x)
```

### Explanation

- `4` represents the fifth column position because indexing starts from 0.
- `"Location"` is the name of the new column.
- The list contains the location of each employee.

**Output:**

The new `Location` column will be inserted after the `YOE` column.

**Note:** `insert()` modifies the original DataFrame and returns `None`. Therefore, use `x.insert()` directly instead of assigning its result to another variable.

---

## 3.2 describe()

**Definition:**

The `describe()` method generates descriptive statistical information about the columns of a DataFrame.

It provides information such as count, mean, standard deviation, minimum, maximum, and quartiles.

### Syntax

```python
DataFrame.describe()
```

### Example 1: Default describe()

```python
print(x.describe())
```

**Explanation:**

By default, `describe()` generates statistical information for numerical columns.

### Example 2: describe(include="number")

```python
print(x.describe(include="number"))
```

**Explanation:**

It generates descriptive statistics only for numerical columns.

Examples:
- AGE
- SAL
- YOE

### Example 3: describe(include="object")

```python
print(x.describe(include="object"))
```

**Explanation:**

It generates descriptive statistics for object-type columns.

For example:
- NAME
- DEPT
- Location

It provides:
- Count
- Unique values
- Most frequent value (top)
- Frequency of the most frequent value (freq)

### Example 4: describe(include="all")

```python
print(x.describe(include="all"))
```

**Explanation:**

It generates descriptive statistics for all columns, including numerical and object-type columns.

---

## 3.3 assign()

**Definition:**

The `assign()` method is used to create new columns or assign values to multiple columns in a DataFrame.

### Syntax

```python
DataFrame.assign(column_name=values)
```

### Example

```python
print(
    x.assign(
        T1=[10,20,30,40,50,60,70,80,90,100],
        T2=[11,12,13,14,15,16,17,18,19,20]
    )
)
```

### Explanation

- `T1` creates a new column with values from 10 to 100.
- `T2` creates another new column with values from 11 to 20.
- Both columns are added to the DataFrame.

**Important Points:**

1. We can create multiple columns using `assign()`.
2. New columns are generally added at the end.
3. `assign()` returns a new DataFrame.
4. It does not modify the original DataFrame unless we assign the result back.

Example:

```python
x = x.assign(T1=[10,20,30,40,50,60,70,80,90,100])
```

---

## 3.4 Adding a Column Using Square Brackets

**Definition:**

We can create a new column or update an existing column using square bracket notation.

### Syntax

```python
DataFrame["Column_Name"] = values
```

### Example

```python
x["Total"] = x["SAL"] + 100

print(x)
```

### Explanation

- `x["SAL"]` accesses the salary column.
- `+ 100` adds 100 to every employee's salary.
- `x["Total"]` creates a new column containing the updated salary values.

For example:

Original salary = 10000

New value = 10000 + 100 = 10100

**Note:** Unlike `assign()`, this method directly modifies the original DataFrame.

---

## 3.5 rename()

**Definition:**

The `rename()` method is used to change the names of existing rows or columns in a DataFrame.

### Syntax

```python
DataFrame.rename(columns={"old_name": "new_name"})
```

### Example

```python
print(
    x.rename(
        columns={
            "DEPT": "DEPARTMENT",
            "NAME": "N",
            "AGE": "A"
        }
    )
)
```

### Explanation

- `DEPT` is renamed to `DEPARTMENT`.
- `NAME` is renamed to `N`.
- `AGE` is renamed to `A`.

**Important:**

By default, `rename()` returns a new DataFrame without modifying the original DataFrame.

To modify the original DataFrame:

```python
x.rename(columns={"DEPT": "DEPARTMENT"}, inplace=True)
```

---

## 3.6 drop()

**Definition:**

The `drop()` method is used to remove rows or columns from a DataFrame.

### Syntax

```python
DataFrame.drop(labels, axis=0)
```

**Parameters:**

- `labels`: Name or index of the row or column to remove.
- `axis=0`: Removes rows.
- `axis=1`: Removes columns.
- `inplace=True`: Modifies the original DataFrame.

### Example 1: Dropping Rows

```python
x.drop([3, 7], inplace=True)

print(x)
```

### Explanation

- `[3, 7]` represents the row indexes to remove.
- `inplace=True` modifies the original DataFrame.
- Rows with indexes 3 and 7 will be removed.

### Example 2: Dropping Columns

```python
x.drop(["AGE", "YOE"], axis=1, inplace=True)

print(x)
```

### Explanation

- `["AGE", "YOE"]` represents the columns to remove.
- `axis=1` specifies that columns should be removed.
- `inplace=True` modifies the original DataFrame.

**Remember:**

| Axis | Meaning |
|---|---|
| axis=0 | Rows |
| axis=1 | Columns |

---

# 4. Replacing Values

## 4.1 replace()

**Definition:**

The `replace()` method is used to replace existing values with new values in a Series or DataFrame.

It is commonly used during data cleaning.

### Syntax

```python
DataFrame.replace(old_value, new_value)
```

### Example 1: Replacing a Single Value

```python
print(x["SAL"].replace(4000, 5555))
```

### Explanation

- `x["SAL"]` accesses the salary column.
- `4000` is the existing value.
- `5555` is the replacement value.

All occurrences of 4000 will be replaced with 5555 in the returned Series.

### Example 2: Replacing Multiple Values

```python
print(
    x["SAL"].replace({
        4000: 5555,
        6000: 8888
    })
)
```

### Explanation

We use a dictionary to replace multiple values.

- 4000 will be replaced with 5555.
- 6000 will be replaced with 8888.

**Note:** `replace()` does not modify the original data by default.

To update the original DataFrame:

```python
x["SAL"] = x["SAL"].replace({
    4000: 5555,
    6000: 8888
})
```

---

# 5. Statistical Functions

Pandas provides several statistical functions that help us analyse numerical data.

For the following examples, we are using the `SAL` column.

## 5.1 sum()

**Definition:**

The `sum()` function calculates the total of all values in a Series or DataFrame.

### Example

```python
print(x["SAL"].sum())
```

**Explanation:**

It calculates the total salary of all employees.

## 5.2 mean()

**Definition:**

The `mean()` function calculates the average of numerical values.

### Example

```python
print(x["SAL"].mean())
```

**Formula:**

Mean = Sum of all values / Number of values

## 5.3 mode()

**Definition:**

The `mode()` function returns the most frequently occurring value in a Series or DataFrame.

### Example

```python
print(x["SAL"].mode())
```

**Explanation:**

It returns the salary value that occurs most frequently.

If multiple values have the same highest frequency, it returns all of them.

## 5.4 median()

**Definition:**

The `median()` function returns the middle value of a sorted numerical dataset.

### Example

```python
print(x["SAL"].median())
```

**Explanation:**

- First, values are arranged in ascending order.
- Then, the middle value is calculated.
- If there are two middle values, their average is returned.

## 5.5 max()

**Definition:**

The `max()` function returns the highest value from a Series or DataFrame.

### Example

```python
print(x["SAL"].max())
```

**Explanation:**

It returns the highest salary among all employees.

## 5.6 min()

**Definition:**

The `min()` function returns the smallest value from a Series or DataFrame.

### Example

```python
print(x["SAL"].min())
```

**Explanation:**

It returns the lowest salary among all employees.

## 5.7 count()

**Definition:**

The `count()` function returns the number of non-null values in a Series or DataFrame.

### Example

```python
print(x["SAL"].count())
```

**Explanation:**

It counts the number of salary values that are not missing.

**Important:** `count()` does not count NULL or NaN values.

---

## 5.8 agg()

**Definition:**

The `agg()` method, also called `aggregate()`, is used to apply one or multiple functions to a Series or DataFrame.

It allows us to calculate multiple statistical values in a single statement.

### Syntax

```python
DataFrame["Column"].agg(["function1", "function2"])
```

### Example

```python
print(
    x["SAL"].agg([
        "sum",
        "mean",
        "median",
        "max",
        "min",
        "count"
    ])
)
```

### Explanation

This single statement calculates:

| Function | Purpose |
|---|---|
| sum | Total salary |
| mean | Average salary |
| median | Middle salary |
| max | Highest salary |
| min | Lowest salary |
| count | Number of non-null salaries |

**Advantage:**

Instead of writing separate statements for every statistical calculation, we can use `agg()` to perform multiple calculations together.

---

# 6. Handling Missing Values (NULL Values)

Missing values are common in real-world datasets.

Pandas provides several methods to identify, fill, and remove missing values.

Let's create a DataFrame containing missing values.

### Code

```python
sname = ["Ravi", None, "Joy", None]

sub = [None, "Java", None, "PowerBI"]

score = [45, None, 47, None]

details = pd.DataFrame({
    "SNAME": sname,
    "SUB": sub,
    "Score": score
})

print(details)
```

### Output

| | SNAME | SUB | Score |
|---|---|---|---|
| 0 | Ravi | None | 45 |
| 1 | None | Java | NaN |
| 2 | Joy | None | 47 |
| 3 | None | PowerBI | NaN |

**Note:** Pandas may represent missing values as `NaN` instead of Python's `None`.

---

## 6.1 isnull()

**Definition:**

The `isnull()` method checks whether values in a Series or DataFrame are missing.

It returns:
- `True` if the value is missing.
- `False` if the value is present.

### Example

```python
print(details["Score"].isnull())
```

### Explanation

It checks every value in the `Score` column and identifies missing values.

**Alternative:**

```python
print(details.isnull())
```

This checks missing values in the entire DataFrame.

## 6.2 notnull()

**Definition:**

The `notnull()` method checks whether values are present in a Series or DataFrame.

It returns:
- `True` if the value is not missing.
- `False` if the value is missing.

### Example

```python
print(details.notnull())
```

### Explanation

It checks every value in the DataFrame and identifies non-missing values.

**Difference:**

| isnull() | notnull() |
|---|---|
| Identifies missing values | Identifies available values |
| Missing value = True | Available value = True |

---

## 6.3 fillna()

**Definition:**

The `fillna()` method is used to replace missing values with a specified value.

### Syntax

```python
DataFrame.fillna(value)
```

### Example

```python
print(details.fillna(333))
```

### Explanation

- `fillna()` identifies missing values.
- `333` is used as the replacement value.
- All missing values in the DataFrame are replaced with 333.

**Note:** By default, it returns a new DataFrame and does not modify the original DataFrame.

---

## 6.4 ffill() – Forward Fill

**Definition:**

The `ffill()` method fills missing values using the previous available value.

### Syntax

```python
DataFrame.ffill()
```

### Example

```python
print(details.ffill())
```

### Explanation

It fills missing values by copying the previous non-missing value.

For example:

| Original | After ffill() |
|---|---|
| Ravi | Ravi |
| NaN | Ravi |
| Joy | Joy |
| NaN | Joy |

**Important:** Forward fill works from top to bottom by default.

---

## 6.5 bfill() – Backward Fill

**Definition:**

The `bfill()` method fills missing values using the next available value.

### Syntax

```python
DataFrame.bfill()
```

### Example

```python
print(details.bfill())
```

### Explanation

It fills missing values by copying the next non-missing value.

For example:

| Original | After bfill() |
|---|---|
| Ravi | Ravi |
| NaN | Joy |
| Joy | Joy |
| NaN | NaN |

The last missing value remains missing because there is no next available value.

**Difference between ffill() and bfill():**

| ffill() | bfill() |
|---|---|
| Forward fill | Backward fill |
| Uses previous value | Uses next value |
| Works from top to bottom | Works from bottom to top |

---

## 6.6 dropna()

**Definition:**

The `dropna()` method is used to remove rows or columns containing missing values.

### Syntax

```python
DataFrame.dropna()
```

### Example

```python
print(details.dropna())
```

### Explanation

By default:
- `dropna()` removes rows containing at least one missing value.
- Rows without missing values are retained.

### Additional Examples

Remove columns containing missing values:

```python
print(details.dropna(axis=1))
```

Remove rows only when all values are missing:

```python
print(details.dropna(how="all"))
```

**Important Parameters:**

| Parameter | Purpose |
|---|---|
| axis=0 | Remove rows |
| axis=1 | Remove columns |
| how="any" | Remove rows/columns having at least one missing value |
| how="all" | Remove rows/columns only when all values are missing |
| inplace=True | Modify the original DataFrame |

---

# 7. Handling Duplicate Values

Duplicate records can affect the accuracy of data analysis.

Pandas provides methods to identify and remove duplicate records.

Let's create a DataFrame containing duplicate IDs.

### Code

```python
d = pd.DataFrame({
    "ID": [100, 200, 300, 400, 500, 200]
})

print(d)
```

### Output

| Index | ID |
|---|---|
| 0 | 100 |
| 1 | 200 |
| 2 | 300 |
| 3 | 400 |
| 4 | 500 |
| 5 | 200 |

Here, ID 200 appears twice.

---

## 7.1 duplicated()

**Definition:**

The `duplicated()` method identifies duplicate rows in a DataFrame or duplicate values in a Series.

It returns Boolean values:
- `True` for duplicate records.
- `False` for non-duplicate records.

### Syntax

```python
DataFrame.duplicated()
```

### Example

```python
print(d[d.duplicated()])
```

### Explanation

- `d.duplicated()` checks for duplicate rows.
- It returns a Boolean Series.
- `d[d.duplicated()]` filters the DataFrame and displays only duplicate rows.

**Output:**

| Index | ID |
|---|---|
| 5 | 200 |

**Important:** By default, the first occurrence is considered original, and subsequent occurrences are marked as duplicates.

---

## 7.2 drop_duplicates()

**Definition:**

The `drop_duplicates()` method removes duplicate rows from a DataFrame.

### Syntax

```python
DataFrame.drop_duplicates()
```

### Example

```python
print(d.drop_duplicates())
```

### Explanation

- It identifies duplicate rows.
- It keeps the first occurrence by default.
- It removes subsequent duplicate occurrences.
- It returns a DataFrame without duplicate rows.

### Additional Examples

Keep the last occurrence:

```python
print(d.drop_duplicates(keep="last"))
```

Remove all occurrences of duplicated records:

```python
print(d.drop_duplicates(keep=False))
```

Modify the original DataFrame:

```python
d.drop_duplicates(inplace=True)
```

**Important Parameters:**

| Parameter | Purpose |
|---|---|
| keep="first" | Keep the first occurrence |
| keep="last" | Keep the last occurrence |
| keep=False | Remove all duplicated occurrences |
| inplace=True | Modify the original DataFrame |

---

# 8. astype()

**Definition:**

The `astype()` method is used to change the data type of a Series or DataFrame column.

It is useful when we need to convert data into a particular data type during data cleaning.

### Syntax

```python
DataFrame["Column"].astype("datatype")
```

### Example

```python
print(x["SAL"].astype("float"))
```

### Explanation

- `x["SAL"]` accesses the salary column.
- `astype("float")` converts the salary values into floating-point numbers.

For example:

Original value: `10000`

After conversion: `10000.0`

### Common Data Types

| Data Type | Description |
|---|---|
| int | Integer values |
| float | Decimal values |
| str | String values |
| object | General Python objects, commonly strings |
| bool | Boolean values |

### Additional Examples

Convert salary into integer:

```python
x["SAL"].astype("int")
```

Convert age into float:

```python
x["AGE"].astype("float")
```

Convert department into string:

```python
x["DEPT"].astype("str")
```

**Note:** `astype()` returns a converted Series or DataFrame. To update the original column, assign the result back.

```python
x["SAL"] = x["SAL"].astype("float")
```

---

# 9. Complete List of Functions and Methods

The following table contains all the Pandas functions and methods covered in this practice.

| No. | Function / Method | Description |
|---|---|---|
| 1 | `pd.DataFrame()` | Creates a DataFrame |
| 2 | `insert()` | Inserts a new column at a specified position |
| 3 | `describe()` | Generates descriptive statistics |
| 4 | `assign()` | Creates one or multiple new columns |
| 5 | `rename()` | Renames rows or columns |
| 6 | `drop()` | Removes rows or columns |
| 7 | `replace()` | Replaces existing values |
| 8 | `sum()` | Calculates the total |
| 9 | `mean()` | Calculates the average |
| 10 | `mode()` | Returns the most frequent value |
| 11 | `median()` | Returns the middle value |
| 12 | `max()` | Returns the maximum value |
| 13 | `min()` | Returns the minimum value |
| 14 | `count()` | Counts non-null values |
| 15 | `agg()` | Applies multiple aggregation functions |
| 16 | `isnull()` | Identifies missing values |
| 17 | `notnull()` | Identifies non-missing values |
| 18 | `fillna()` | Replaces missing values |
| 19 | `ffill()` | Fills missing values using previous values |
| 20 | `bfill()` | Fills missing values using next values |
| 21 | `dropna()` | Removes rows or columns containing missing values |
| 22 | `duplicated()` | Identifies duplicate records |
| 23 | `drop_duplicates()` | Removes duplicate records |
| 24 | `astype()` | Changes the data type |

---

# 10. Important Concepts to Remember

### 1. inplace=True vs inplace=False

**inplace=True:**

Modifies the original DataFrame directly.

Example:

```python
x.drop([3, 7], inplace=True)
```

**inplace=False:**

Returns a modified copy without changing the original DataFrame. This is the default for many Pandas methods.

Example:

```python
new_df = x.drop([3, 7])
```

### 2. Difference Between assign() and insert()

| assign() | insert() |
|---|---|
| Creates new columns | Creates a new column |
| Can create multiple columns | Creates one column per call |
| Adds columns at the end | Adds a column at a specified position |
| Returns a new DataFrame | Modifies the original DataFrame |
| Does not use inplace | Does not use inplace |

### 3. Difference Between drop() and dropna()

| drop() | dropna() |
|---|---|
| Removes specified rows or columns | Removes rows or columns containing missing values |
| Can remove data using labels | Removes data based on missing values |
| Uses axis to select rows or columns | Uses axis to select rows or columns |

### 4. Difference Between duplicated() and drop_duplicates()

| duplicated() | drop_duplicates() |
|---|---|
| Identifies duplicate records | Removes duplicate records |
| Returns Boolean values | Returns a DataFrame |
| Does not remove data | Removes duplicate rows from the returned DataFrame |

---

# 11. Conclusion

In this practice, we covered important Pandas DataFrame operations used in data analysis and data cleaning.

The topics include:

- Creating DataFrames.
- Adding and removing columns.
- Renaming columns.
- Generating descriptive statistics.
- Performing mathematical calculations.
- Replacing existing values.
- Handling missing values.
- Identifying and removing duplicate records.
- Converting data types.

These functions and methods are useful when working with real-world datasets and preparing data for analysis using Python, SQL, Excel, and Power BI.

**Next Step:** Practice these methods using different datasets to understand how they work with real-world data.
