# Write your MySQL query statement below
select a1.id
from Weather a1
join weather a2
on  datediff(a1.recordDate,a2.recordDate)=1 and a1.temperature > a2.temperature