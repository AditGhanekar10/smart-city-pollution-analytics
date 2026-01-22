-- Create table
DROP TABLE IF EXISTS pollution_daily;

CREATE TABLE pollution_daily (
    date TEXT,
    avg_pm2_5 REAL
);

-- This table will be populated from CSV using a tool
