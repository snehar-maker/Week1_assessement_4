#!/usr/bin/env python
# coding: utf-8

# # Week 1 Assessment - Employee Salary Analysis
# 
# This notebook explores `data/employees.csv`: salaries by department and city, with charts saved to `reports/`.

# ## 1. Setup
# Import the libraries and work out the project folders, so the code runs from `notebooks/`, `src/` or the project root.

# In[4]:


from pathlib import Path

import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path.cwd().parent if Path.cwd().name in ("notebooks", "src") else Path.cwd()
DATA = ROOT / "data" / "employees.csv"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)
print("Data file:", DATA)


# ## 2. Load the data

# In[5]:


df = pd.read_csv(DATA)
print(df.head(8))


# ## 3. Explore the data
# ### 3.1 Structure

# In[6]:


df.info()


# ### 3.2 Summary statistics

# In[7]:


print(df.describe())


# ## 4. Department summary
# Headcount, average and maximum salary per department.

# In[8]:


dept = (df.groupby("department")
          .agg(headcount=("id", "count"),
               avg_salary=("salary", "mean"),
               max_salary=("salary", "max"))
          .round(0)
          .sort_values("avg_salary", ascending=False))
print(dept)


# ## 5. City breakdown

# In[9]:


city = (df.groupby("city")
          .agg(headcount=("id", "count"), avg_salary=("salary", "mean"))
          .round(0)
          .sort_values("headcount", ascending=False))
print(city)


# ## 6. High earners
# Employees earning above 50,000.

# In[10]:


high = df[df["salary"] > 50000]
print(f"{len(high)} of {len(df)} employees earn above 50,000")
print(high[["name", "department", "salary"]])


# ## 7. Performance check with `%timeit`
# How long does the high-earner filter take on this data?

# In[11]:


get_ipython().run_line_magic('timeit', 'df[df["salary"] > 50000]')


# ## 8. Charts
# ### 8.1 Average salary by department

# In[12]:


fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(dept.index, dept["avg_salary"], color="#4C72B0", label="Average salary")
ax.axhline(df["salary"].mean(), color="#C44E52", linestyle="--",
           label=f"Company average ({df['salary'].mean():,.0f})")
ax.set_title("Average Salary by Department")
ax.set_xlabel("Department")
ax.set_ylabel("Average salary")
ax.legend()
fig.tight_layout()
fig.savefig(REPORTS / "avg_salary_by_department.png", dpi=120)
plt.close(fig)
print("Saved reports/avg_salary_by_department.png")


# ### 8.2 Employees by city

# In[13]:


fig, ax = plt.subplots(figsize=(8, 5))
ax.bar(city.index, city["headcount"], color="#55A868", label="Employees")
ax.set_title("Employees by City")
ax.set_xlabel("City")
ax.set_ylabel("Number of employees")
ax.legend()
fig.tight_layout()
fig.savefig(REPORTS / "employees_by_city.png", dpi=120)
plt.close(fig)
print("Saved reports/employees_by_city.png")


# ## 9. Findings
# 1. The company has 8 employees in 4 departments; the average salary is 58,500 and the median is 56,000.
# 2. IT is the largest department (3 employees) with an average salary of about 67,667.
# 3. Finance has the highest average salary (90,000), but it is a single employee.
# 4. Sales has the lowest average salary (41,000), about 17,500 below the company average.
# 5. Chennai is the main location with 4 of 8 employees, and 5 of 8 employees earn above 50,000.
