# Write your MySQL query statement below
with etc as (SELECT *,
       DENSE_RANK() OVER (
           PARTITION BY departmentId
           order by salary desc
       ) AS salary_rank
FROM Employee)

select et.name as Employee,et.salary as Salary,d.name as Department
from etc et join Department d
ON et.departmentId = d.id
where et.salary_rank <=3