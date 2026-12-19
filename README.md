# 📊 InternNova Week 2 — Data Analysis with NumPy & Pandas

## A Practical Python Data Analytics Assignment

Data Analytics Internship Program @ InternNova

"A hands-on Week 2 Python repository built and tested from scratch by Nishant Tyagi (B.Tech CSE, SCET Ghaziabad) to master numerical computing and data manipulation for Data Analytics."

---

# 📌 PROJECT OVERVIEW

**InternNova Week 2 — Data Analysis with NumPy & Pandas** is a collection of hands-on data analytics programs developed as part of the Data Analytics Internship Program at InternNova.

Built from scratch using Python 3, NumPy, and Pandas in Visual Studio Code, this assignment focuses on developing strong practical skills in numerical computation, data wrangling, and exploratory data analysis through structured exercises.

The repository covers essential data analytics concepts, including NumPy array creation, indexing and slicing, mathematical and statistical operations, Pandas Series and DataFrames, reading and inspecting datasets, selecting, filtering, and sorting data, handling missing values, merging, concatenating, grouping, pivot tables, exporting clean datasets, and an end-to-end **Sales Data Cleaning & Analysis Mini Project**.

---

# 🎯 LEARNING OBJECTIVES

- Understand numerical computing and multi-dimensional array operations using **NumPy**.
- Perform array indexing, slicing, fancy indexing, and boolean conditional filtering.
- Compute vectorized mathematical and statistical metrics across axes.
- Create, inspect, and manipulate tabular datasets using **Pandas Series** and **DataFrames**.
- Apply label-based (`loc`) and position-based (`iloc`) selection, filtering, and sorting.
- Diagnose and clean missing or corrupted data using `dropna()` and `fillna()`.
- Combine and summarize relational datasets using `merge()`, `concat()`, `groupby()`, and `pivot_table()`.
- Export processed datasets cleanly and build an end-to-end **Sales Data Analysis Mini Project**.

---

# 📚 ASSIGNMENT MODULES & TASKS

## 🔢 TASK 01 — NUMPY ARRAYS
File: `Task_01_NumPy_Arrays/task1_numpy_arrays.py`

Introduces the fundamentals of multi-dimensional numerical arrays using NumPy.

**KEY FEATURES**
- Creates 1D, 2D, and 3D NumPy arrays using `np.array()`, `np.arange()`, and `np.linspace()`.
- Inspects array metadata including `shape`, `ndim`, `size`, and `dtype`.
- Reshapes and flattens arrays dynamically using `reshape()` and `flatten()`.

**Concepts Covered:** `np.array()`, `arange()`, `linspace()`, `reshape()`, array dimensions, and data types.

---

## 🎯 TASK 02 — NUMPY INDEXING & SLICING
File: `Task_02_NumPy_Indexing/task2_numpy_indexing.py`

Demonstrates precise data extraction and conditional filtering on NumPy arrays.

**KEY FEATURES**
- Accesses specific elements, rows, columns, and sub-matrices using 1D and 2D slicing.
- Applies fancy indexing to extract non-contiguous elements.
- Uses boolean conditional masking to filter values meeting specific numeric criteria.

**Concepts Covered:** Array indexing, multi-dimensional slicing, fancy indexing, and boolean masking.

---

## 🧮 TASK 03 — NUMPY MATH & STATISTICS
File: `Task_03_NumPy_Math_Stats/task3_numpy_math_stats.py`

Implements vectorized mathematical computations and descriptive statistical analysis.

**KEY FEATURES**
- Performs fast element-wise arithmetic operations (`+`, `-`, `*`, `/`) without Python loops.
- Computes statistical metrics including `mean()`, `median()`, `std()`, `var()`, `min()`, and `max()`.
- Performs axis-specific aggregations across rows (`axis=1`) and columns (`axis=0`).

**Concepts Covered:** Vectorized operations, universal functions, descriptive statistics, and axis aggregations.

---

## 📋 TASK 04 — PANDAS SERIES & DATAFRAME
File: `Task_04_Pandas_Series_DataFrame/task4_pandas_series_dataframe.py`

Introduces core tabular data structures in Pandas for structured data modeling.

**KEY FEATURES**
- Constructs custom-indexed 1D **Pandas Series** from lists and NumPy arrays.
- Builds multi-column 2D **Pandas DataFrames** from Python dictionaries and lists.
- Demonstrates adding new columns, modifying values, and deleting columns dynamically.

**Concepts Covered:** `pd.Series()`, `pd.DataFrame()`, custom indexing, and column manipulation.

---

## 🔍 TASK 05 — READING & INSPECTING DATA
File: `Task_05_Reading_Inspecting/task5_reading_inspecting.py`

Demonstrates loading external datasets and performing rapid structural diagnostics.

**KEY FEATURES**
- Loads structured tabular data into Pandas DataFrames using `pd.read_csv()`.
- Inspects dataset previews using `head()` and `tail()`.
- Audits data types, non-null counts, and summary statistics via `info()`, `describe()`, and `shape`.

**Concepts Covered:** `read_csv()`, `head()`, `tail()`, `info()`, `describe()`, and exploratory inspection.

---

## 🗂️ TASK 06 — SELECTING, FILTERING & SORTING
File: `Task_06_Selecting_Filtering_Sorting/task6_selecting_filtering_sorting.py`

Explores precision querying, conditional filtering, and multi-column sorting in Pandas.

**KEY FEATURES**
- Extracts specific rows and columns using label-based (`loc[]`) and integer-position-based (`iloc[]`) indexing.
- Filters DataFrames using single and compound logical conditions (`&`, `|`, `~`).
- Sorts records in ascending and descending order using `sort_values()`.

**Concepts Covered:** `loc[]`, `iloc[]`, boolean conditional filtering, logical operators, and `sort_values()`.

---

## 🧹 TASK 07 — HANDLING MISSING VALUES
File: `Task_07_Handling_Missing_Values/task7_handling_missing_values.py`

Demonstrates data cleaning workflows to detect and handle incomplete or null records.

**KEY FEATURES**
- Detects missing values (`NaN`/`None`) across columns using `isnull()` and `isnull().sum()`.
- Removes incomplete rows or columns selectively using `dropna()`.
- Imputes missing entries using statistical values (`mean`, `median`) and constants via `fillna()`.

**Concepts Covered:** `isnull()`, `dropna()`, `fillna()`, missing data auditing, and imputation strategies.

---

## 🔗 TASK 08 — MERGE, CONCAT, GROUPBY & PIVOT
File: `Task_08_Merge_Concat_GroupBy_Pivot/task8_merge_concat_groupby_pivot.py`

Demonstrates relational data combination and multi-dimensional analytical summarization.

**KEY FEATURES**
- Combines multiple DataFrames using SQL-style joins (`inner`, `left`, `right`, `outer`) via `pd.merge()`.
- Stacks datasets vertically and horizontally using `pd.concat()`.
- Computes group-level metrics using `groupby()` and builds cross-tabulations via `pivot_table()`.

**Concepts Covered:** `merge()`, `concat()`, `groupby()`, aggregation functions, and `pivot_table()`.

---

## 💾 TASK 09 — EXPORTING DATA
File: `Task_09_Exporting_Data/task9_exporting_data.py`

Introduces clean data serialization workflows to save processed DataFrames for external use.

**KEY FEATURES**
- Exports cleaned and transformed DataFrames to external CSV files using `to_csv()`.
- Prevents redundant index column generation using `index=False`.
- Verifies exported file integrity by reloading and inspecting the saved output.

**Concepts Covered:** `to_csv()`, `index=False`, file serialization, and clean data export.

---

## 📈 TASK 10 — SALES DATA CLEANING & ANALYSIS MINI PROJECT
File: `Task_10_Mini_Project/Task10_Mini_Project.py`

An end-to-end data analytics mini-project that applies the complete data cleaning and exploratory analysis pipeline on a raw sales dataset.

**KEY FEATURES**
- **Data Ingestion:** Loads raw transactional records from `sales_data.csv` into a Pandas DataFrame.
- **Data Cleaning:** Identifies and resolves missing values, removes duplicate records, and standardizes column data types.
- **Analytical Insights:** Computes total revenue, category-wise sales performance, and key summary metrics.
- **Clean Export:** Saves the finalized, analysis-ready dataset to `cleaned_sales_data.csv`.

**Concepts Covered:** End-to-end data wrangling, missing value imputation, deduplication, KPI aggregation, and CSV export.

**Mini Project Goal:** Apply NumPy and Pandas fundamentals to clean a raw real-world dataset and generate actionable sales insights.

---

# 📁 REPOSITORY STRUCTURE

```text
InternNova-Week2-Assignment/
├── Task_01_NumPy_Arrays/
│   └── task1_numpy_arrays.py
├── Task_02_NumPy_Indexing/
│   └── task2_numpy_indexing.py
├── Task_03_NumPy_Math_Stats/
│   └── task3_numpy_math_stats.py
├── Task_04_Pandas_Series_DataFrame/
│   └── task4_pandas_series_dataframe.py
├── Task_05_Reading_Inspecting/
│   └── task5_reading_inspecting.py
├── Task_06_Selecting_Filtering_Sorting/
│   └── task6_selecting_filtering_sorting.py
├── Task_07_Handling_Missing_Values/
│   └── task7_handling_missing_values.py
├── Task_08_Merge_Concat_GroupBy_Pivot/
│   └── task8_merge_concat_groupby_pivot.py
├── Task_09_Exporting_Data/
│   └── task9_exporting_data.py
├── Task_10_Mini_Project/
│   ├── Task10_Mini_Project.py
│   ├── sales_data.csv
│   └── cleaned_sales_data.csv
├── Task_Output_Screenshots/
│   ├── Task_01_NumPy.png
│   ├── Task_02_Numpy_Indexing.png
│   ├── Task_03_NumPy_Mathematical.png
│   ├── Task_04_Pandas_Series.png
│   ├── Task_05_Reading_Inspecting1.png
│   ├── Task_05_Reading_Inspecting2.png
│   ├── Task_06_Selecting_Filtering_Sorting1.png
│   ├── Task_06_Selecting_Filtering_Sorting2.png
│   ├── Task_07_Handling_Missing_Values1.png
│   ├── Task_07_Handling_Missing_Values2.png
│   ├── Task_08_Merge_Concat_GroupBy_Pivot.png
│   ├── Task_09_Exporting_Data.png
│   ├── Task_10_Mini_Project1.png
│   └── Task_10_Mini_Project2.png
└── README.md
```

*Note: Adjust `.py` script filenames in the tree above if your individual script names differ slightly inside each folder.*

---

# 🛠️ TECH STACK & DEVELOPMENT ENVIRONMENT

| Technology | Purpose |
| :--- | :--- |
| **Python 3** | Core programming language |

<hr>

<h1 align="center">🚀 HOW TO RUN LOCALLY</h1>

<p align="center">
  Follow these steps to install dependencies and run the project on your local machine.
</p>

<h2>🔹 STEP 1 — INSTALL PYTHON & REQUIRED LIBRARIES</h2>

<p>Download Python 3 from the official website:</p>

<p>
  <a href="https://www.python.org/downloads/"><b>Download Python 3</b></a>
</p>

<p>Verify Python installation:</p>

```bash
python --version
```

<p>Install the required libraries:</p>

```bash
pip install numpy pandas
```

<h2>🔹 STEP 2 — CLONE THE REPOSITORY</h2>

```bash
git clone https://github.com/nishanttyagi8630/InternNova-Week2-Assignment.git
```

<h2>🔹 STEP 3 — NAVIGATE TO THE PROJECT DIRECTORY</h2>

```bash
cd InternNova-Week2-Assignment
```

<h2>🔹 STEP 4 — RUN AN ASSIGNMENT TASK</h2>

<p><b>Run the Sales Data Cleaning & Analysis Mini Project:</b></p>

```bash
python Task_10_Mini_Project/Task10_Mini_Project.py
```

<p><b>Example: Run the first NumPy assignment:</b></p>

```bash
python Task_01_NumPy_Arrays/task1_numpy_arrays.py
```

<h2>🔹 STEP 5 — INTERACT & EXPLORE THE OUTPUTS</h2>

<ul>
  <li>Review program outputs in the terminal.</li>
  <li>Verify generated CSV files, including <code>cleaned_sales_data.csv</code>.</li>
  <li>Compare results with screenshots inside <code>Task_Output_Screenshots/</code>.</li>
</ul>

<hr>

<h1 align="center">💡 SKILLS DEMONSTRATED</h1>

<ul>
  <li>Numerical Computing with NumPy</li>
  <li>Multi-Dimensional Array Creation and Reshaping</li>
  <li>Array Indexing, Slicing, and Boolean Masking</li>
  <li>Vectorized Mathematical and Statistical Operations</li>
  <li>Pandas Series and DataFrame Modeling</li>
  <li>Dataset Ingestion and Exploratory Data Inspection</li>
  <li>Label-Based (<code>loc</code>) and Position-Based (<code>iloc</code>) Data Selection</li>
  <li>Conditional Filtering and Multi-Column Sorting</li>
  <li>Missing Value Detection and Imputation (<code>dropna()</code> / <code>fillna()</code>)</li>
  <li>Data Merging, Concatenation, GroupBy, and Pivot Tables</li>
  <li>Clean Data Serialization and CSV Exporting</li>
  <li>End-to-End Sales Data Wrangling and Analysis</li>
  <li>Git and GitHub Fundamentals</li>
</ul>

<hr>

<h1 align="center">👨‍💻 AUTHOR</h1>

<h2 align="center">Nishant Tyagi</h2>

<p align="center">
  <b>Degree:</b> B.Tech — Computer Science Engineering (CSE)<br>
  <b>College:</b> Sanskar College of Engineering and Technology (SCET), Ghaziabad<br>
  <b>Role:</b> Data Analytics Intern @ InternNova
</p>

<hr>

<h1 align="center">🔗 CONNECT & EXPLORE</h1>

<p align="center">
  <a href="https://github.com/nishanttyagi8630">
    <img src="https://img.shields.io/badge/GitHub-nishanttyagi8630-181717?style=for-the-badge&logo=github" alt="GitHub">
  </a>
</p>

<p align="center">
  <b>Repository:</b> InternNova Week 2 — Data Analysis Assignment
</p>

<hr>

<h1 align="center">🙌 ACKNOWLEDGEMENTS</h1>

<p align="center">
  Thanks to <b>InternNova</b> for providing the opportunity to strengthen practical data analytics skills with NumPy and Pandas through hands-on assignments as part of the Data Analytics Internship Program.
</p>

<br>

<h2 align="center">📊 Built with Python, NumPy & Pandas</h2>

<h3 align="center">Learning by Doing 🚀</h3>

<p align="center">
  <b>InternNova Week 2 — Data Analysis with NumPy & Pandas</b>
</p>


