# Write your MySQL query statement below
WITH CTE AS (select *,
sum(weight) over (order  by turn) as total_weight
from Queue)

select person_name
from CTE
where total_weight<=1000
order by turn desc
limit 1;