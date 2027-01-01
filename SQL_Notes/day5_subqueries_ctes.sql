select emp_name, salary from employees where salary>(select avg(salary) from employees);
select dept_id from departments where dept_id not in (select distinct dept_id from employees);

with dept_summary as ( select dept_id, sum(salary) as total_payout, count(emp_id) from employees group by dept_id) 
select dept_name, total_payout from departments d2 join dept_summary d1 on d1.dept_id=d2.dept_id where total_payout>200000;

with dept_avg as (select dept_id, avg(salary) as avg_salary from employees group by dept_id)
select e.dept_id, emp_name, salary, avg_salary from dept_avg d join employees e on d.dept_id=e.dept_id
where e.salary>d.avg_salary;

with dept_avg as (select dept_id, avg(salary) as avg_salary from employees group by dept_id),
hda as (select max(avg_salary) as h_d_a from dept_avg)
select dept_id, avg_salary from dept_avg da join hda on avg_salary=h_d_a;
