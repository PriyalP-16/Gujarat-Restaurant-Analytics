//1. Restaurant count by city
SELECT city, COUNT(*) AS total_restaurants
FROM restaurants
GROUP BY city
ORDER BY total_restaurants DESC;
//2. Top 10 cities
SELECT city, COUNT(*) AS total_restaurants
FROM restaurants
GROUP BY city
ORDER BY total_restaurants DESC
LIMIT 10;
//3. Average cost by city
SELECT city,
       ROUND(AVG(cost_for_two), 2) AS average_cost
FROM restaurants
GROUP BY city
ORDER BY average_cost DESC;
//4. Top 10 cuisines
SELECT cuisines, COUNT(*) AS restaurant_count
FROM restaurants
WHERE cuisines IS NOT NULL
  AND cuisines <> 'Not specified'
GROUP BY cuisines
ORDER BY restaurant_count DESC
LIMIT 10;
//5. Restaurant types
SELECT kind_label, COUNT(*) AS total
FROM restaurants
GROUP BY kind_label
ORDER BY total DESC;
//6. Most expensive listings
SELECT name, city, cost_for_two
FROM restaurants
WHERE cost_for_two IS NOT NULL
ORDER BY cost_for_two DESC
LIMIT 10;
//7. Budget-friendly listings
SELECT name, city, cost_for_two
FROM restaurants
WHERE cost_for_two IS NOT NULL
ORDER BY cost_for_two ASC
LIMIT 10;
//8. Available ratings
SELECT COUNT(*) AS rated_restaurants,
       ROUND(AVG(rating), 2) AS average_rating
FROM restaurants
WHERE rating IS NOT NULL;
//9. Average rating by city
SELECT city,
       ROUND(AVG(rating), 2) AS average_rating,
       COUNT(rating) AS rated_listings
FROM restaurants
GROUP BY city
ORDER BY average_rating DESC;
//10. Delivery availability
SELECT city,
       SUM(LOWER(delivery) IN ('true', '1', 'yes')) AS delivery_listings
FROM restaurants
GROUP BY city
ORDER BY delivery_listings DESC;
//11. Dine-in availability
SELECT city,
       SUM(LOWER(dine_in) IN ('true', '1', 'yes')) AS dine_in_listings
FROM restaurants
GROUP BY city
ORDER BY dine_in_listings DESC;
//12. Missing cost analysis
SELECT city,
       COUNT(*) AS total_listings,
       SUM(cost_for_two IS NULL) AS missing_cost,
       ROUND(
           SUM(cost_for_two IS NULL) * 100.0 / COUNT(*), 2
       ) AS missing_percentage
FROM restaurants
GROUP BY city
ORDER BY missing_percentage DESC;