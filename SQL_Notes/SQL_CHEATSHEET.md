# SQL Interview Cheat Sheet (PostgreSQL)

## 1. SQL Clause Execution Order
SQL executes clauses in this exact sequence (which explains why aliases or window functions in `SELECT` cannot be filtered directly inside `WHERE`):
1. `FROM` / `JOIN` (Pick and combine tables)
2. `WHERE` (Filter individual rows **before** grouping)
3. `GROUP BY` (Collapse rows into groups)
4. `HAVING` (Filter aggregated groups **after** `GROUP BY`)
5. `SELECT` (Compute columns, aliases, and window functions)
6. `DISTINCT` (Remove duplicate output rows)
7. `ORDER BY` (Sort the final result)
8. `LIMIT` / `OFFSET` (Restrict number of returned rows)

---

## 2. Joins (`INNER` vs. `LEFT`)
* **`INNER JOIN`:** Returns only rows where the join key exists in **both** tables.
* **`LEFT JOIN`:** Returns **all** rows from the left table, filling unmatched right-table columns with `NULL`.
* **Anti-Join Pattern (Find items with zero matches):**
  ```sql
  SELECT d.dept_name
  FROM departments d
  LEFT JOIN employees e ON d.dept_id = e.dept_id
  WHERE e.emp_id IS NULL;
  ```

---

## 3. Filtering & Aggregation Rules
* **`WHERE` vs. `HAVING`:** Use `WHERE` for raw column conditions (`WHERE salary > 65000`); use `HAVING` for aggregate conditions (`HAVING AVG(salary) > 70000`).
* **PostgreSQL `GROUP BY` Rule:** Every non-aggregated column listed in `SELECT` **must** also appear in `GROUP BY`.
* **`COUNT(*)` vs. `COUNT(col)`:** `COUNT(*)` counts all rows (including `NULL`s); `COUNT(e.emp_id)` ignores `NULL`s (essential when counting `0` matches after a `LEFT JOIN`).

---

## 4. Subqueries & Common Table Expressions (CTEs)
Use CTEs (`WITH ... AS`) to break complex multi-step queries into readable blocks and to filter window function results:
```sql
WITH DeptStats AS (
    SELECT dept_id, ROUND(AVG(salary), 2) AS avg_sal
    FROM employees
    GROUP BY dept_id
)
SELECT d.dept_name, s.avg_sal
FROM departments d
JOIN DeptStats s ON d.dept_id = s.dept_id;
```

---

## 5. Window Functions (`OVER`)
Window functions compute values across related rows **without collapsing them**.
* **`PARTITION BY`:** Splits rows into groups (like `GROUP BY`, but keeps every row).
* **`ORDER BY`:** Defines the ranking/row sequence within each partition.

### Ranking Comparison (Example Salaries: `100, 100, 90`)

| Function | Output | Behavior on Ties |
| :--- | :--- | :--- |
| `ROW_NUMBER()` | `1, 2, 3` | Strictly unique sequential numbers (arbitrary tie-break) |
| `RANK()` | `1, 1, 3` | Same rank for ties, **skips** next rank |
| `DENSE_RANK()` | `1, 1, 2` | Same rank for ties, **no gaps** (best for *Nth highest* queries) |

### Classic Interview Pattern: Nth Highest Salary per Group
```sql
WITH Ranked AS (
    SELECT 
        dept_id,
        emp_name,
        salary,
        DENSE_RANK() OVER (PARTITION BY dept_id ORDER BY salary DESC) AS rnk
    FROM employees
)
SELECT dept_id, emp_name, salary
FROM Ranked
WHERE rnk = 2;
```

### Offset Functions (`LAG` & `LEAD`)
* **`LAG(col) OVER (...)`:** Accesses the value from the **previous** row.
* **`LEAD(col) OVER (...)`:** Accesses the value from the **next** row.
