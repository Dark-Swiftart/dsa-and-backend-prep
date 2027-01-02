select emp_name, salary, row_number() over (order by salary desc) from employees;

select dept_name, emp_name, salary, dense_rank() over (partition by d.dept_id order by e.salary desc ) as ranking
from employees e join departments d on e.dept_id=d.dept_id;

select emp_name, salary from 
(select emp_name, salary, dense_rank() over (order by salary desc) as
ranking from employees) where ranking=2;

with rada as (select dept_id, emp_name, salary, dense_rank() over (partition by dept_id order by salary desc)
as ranking from employees)
select dept_id, emp_name, salary, ranking from rada where ranking<=2;

select dept_id, emp_name, salary, lag(salary) over (partition by dept_id order by salary desc) as prev
from employees;


