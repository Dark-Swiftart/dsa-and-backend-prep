select emp_name, dept_name from employees join departments on employees.dept_id=departments.dept_id;

select dept_name from departments;

select dept_name, count(emp_name) from employees left join departments on employees.dept_id=departments.dept_id group by dept_name;

select round(avg(salary),2) from employees group by dept_id;

select dept_name, count(emp_id) from employees left join departments on employees.dept_id=departments.dept_id group by dept_name having count(emp_id)>2 ;

select dept_name, sum(salary) as total_budget from employees left join departments on employees.dept_id=departments.dept_id group by dept_name having sum(salary)>150000;

select city, count(emp_id) from employees group by city order by count(emp_id) desc ;

select dept_name, max(salary) from employees left join departments on employees.dept_id=departments.dept_id group by dept_name ; 

select dept_name, count(emp_id) from employees left join departments on employees.dept_id=departments.dept_id where salary>65000 group by dept_name;

select dept_name, avg(salary) as avgs from employees left join departments on employees.dept_id=departments.dept_id group by dept_name having avg(salary)>70000 order by avgs desc;
