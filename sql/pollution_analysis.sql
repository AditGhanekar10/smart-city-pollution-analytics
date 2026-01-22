-- 1️⃣ View all data
SELECT *
FROM pollution_daily
ORDER BY date;

--------------------------------------------------

-- 2️⃣ Top 10 most polluted days
SELECT date, avg_pm2_5
FROM pollution_daily
ORDER BY avg_pm2_5 DESC
LIMIT 10;

--------------------------------------------------

-- 3️⃣ Least polluted days
SELECT date, avg_pm2_5
FROM pollution_daily
ORDER BY avg_pm2_5 ASC
LIMIT 10;

--------------------------------------------------

-- 4️⃣ Average pollution across entire period
SELECT ROUND(AVG(avg_pm2_5), 2) AS overall_avg_pm25
FROM pollution_daily;

--------------------------------------------------

-- 5️⃣ Monthly average pollution
SELECT 
    SUBSTR(date, 1, 7) AS month,
    ROUND(AVG(avg_pm2_5), 2) AS avg_pm25
FROM pollution_daily
GROUP BY month
ORDER BY month;

--------------------------------------------------

-- 6️⃣ Days exceeding WHO safe limit (PM2.5 > 15)
SELECT date, avg_pm2_5
FROM pollution_daily
WHERE avg_pm2_5 > 15
ORDER BY avg_pm2_5 DESC;
