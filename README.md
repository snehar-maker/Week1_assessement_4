# Week 1 Assessment - Python, Data and Git

<<<<<<< HEAD
Employee salary analysis of 8 employees across 4 departments.
=======
Employee salary analysis using Python, Pandas and Jupyter notebooks.
>>>>>>> main

Author: Sneha

## Project structure

```
week1-assessment/
├── data/            employees.csv (input data)
├── notebooks/       analysis.ipynb (main analysis)
├── reports/         charts saved by the notebook
├── src/             analysis.py (notebook exported with nbconvert)
├── requirements.txt
└── README.md
```

## Setup

1. Clone the repository
   ```bash
   git clone https://github.com/snehar-maker/week1-assessment.git
   cd week1-assessment
   ```
2. Create and activate a virtual environment
   ```bash
   python -m venv venv
   venv\Scripts\activate        # Windows (PowerShell)
   source venv/Scripts/activate # Windows (Git Bash)
   source venv/bin/activate     # macOS / Linux
   ```
3. Install the dependencies
   ```bash
   pip install -r requirements.txt
   ```
4. Open and run the notebook
   ```bash
   jupyter notebook notebooks/analysis.ipynb
   ```
   or open it in VS Code and click **Run All**.
5. (Optional) Re-export the notebook to a Python script
   ```bash
   jupyter nbconvert --to script notebooks/analysis.ipynb
   mv notebooks/analysis.py src/analysis.py
   ```

## Summary of findings

1. The company has 8 employees in 4 departments; the average salary is 58,500 and the median is 56,000.
2. IT is the largest department (3 employees) with an average salary of about 67,667.
3. Finance has the highest average salary (90,000), but it is a single employee.
4. Sales has the lowest average salary (41,000), about 17,500 below the company average.
5. Chennai is the main location with 4 of 8 employees, and 5 of 8 employees earn above 50,000.
