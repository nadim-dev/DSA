# Write your MySQL query statement below
select p.product_name,sum(o.unit) as unit
from Products p join Orders o
on p.product_id = o.product_id
where YEAR(order_date)=2020 and MONTH(order_date)=2
group by p.product_name
having sum(o.unit)>=100