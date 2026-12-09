# Write your MySQL query statement below

(select u.name as results
from MovieRating m
join Users u
on m.user_id = u.user_id
group by name
order by count(*) desc,u.name asc
limit 1)

union all

(SELECT m.title AS results
FROM Movies m
JOIN MovieRating mo
ON mo.movie_id = m.movie_id
WHERE YEAR(mo.created_at) = 2020
  AND MONTH(mo.created_at) = 2
GROUP BY m.movie_id, m.title
ORDER BY AVG(mo.rating) DESC, m.title ASC
LIMIT 1)

