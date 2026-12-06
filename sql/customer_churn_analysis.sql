-- =====================================
-- CUSTOMER CHURN ANALYSIS
-- Tool: SQLite
-- Dataset: Telco Customer Churn
-- =====================================

-- 1. Total customers

SELECT COUNT(*) AS total_customers
FROM customers;


-- 2. Total churned customers

SELECT COUNT(*) AS churned_customers
FROM customers
WHERE Churn = 'Yes';


-- 3. Overall churn rate

SELECT
    ROUND(
        100.0 * SUM(
            CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS churn_rate
FROM customers;

-- 4. which contract type has the highest churn rate

SELECT
    Contract,

    COUNT(*) AS total_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS churn_rate

FROM customers

GROUP BY Contract

ORDER BY churn_rate DESC;

-- 5. which payment method has the highest churn rate

SELECT
    PaymentMethod,

    COUNT(*) AS total_customers,

    SUM(
        CASE
            WHEN Churn = 'Yes' THEN 1
            ELSE 0
        END
    ) AS churned_customers,

    ROUND(
        100.0 * SUM(
            CASE
                WHEN Churn = 'Yes' THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS churn_rate

FROM customers

GROUP BY PaymentMethod

ORDER BY churn_rate DESC;

-- 6. does customer tenure affect churn rate

SELECT
    CASE
        WHEN tenure <= 12 THEN '0-12 Months'
        WHEN tenure <= 24 THEN '13-24 Months'
        WHEN tenure <= 48 THEN '25-48 Months'
        ELSE '49-72 Months'
    END AS tenure_group,

    COUNT(*) AS total_customers,

    SUM(
        CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
    ) AS churned_customers,

    ROUND(
        100.0 * SUM(
            CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS churn_rate

FROM customers

GROUP BY tenure_group

ORDER BY churn_rate DESC;

-- 7. what is the average monthly charge of churned and retained customers

SELECT
    Churn,

    ROUND(AVG(MonthlyCharges), 2)
        AS average_monthly_charges,

    ROUND(AVG(TotalCharges), 2)
        AS average_total_charges

FROM customers

GROUP BY Churn;

-- 8. which intrest sevice has the highest churn rate

SELECT
    InternetService,

    COUNT(*) AS total_customers,

    SUM(
        CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
    ) AS churned_customers,

    ROUND(
        100.0 * SUM(
            CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
        ) / COUNT(*),
        2
    ) AS churn_rate

FROM customers

GROUP BY InternetService

ORDER BY churn_rate DESC;

-- 9. which customer segments have highest churn 

WITH customer_segments AS (

    SELECT
        Contract,
        InternetService,
        PaymentMethod,

        COUNT(*) AS total_customers,

        SUM(
            CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
        ) AS churned_customers

    FROM customers

    GROUP BY
        Contract,
        InternetService,
        PaymentMethod
)

SELECT
    Contract,
    InternetService,
    PaymentMethod,
    total_customers,
    churned_customers,

    ROUND(
        100.0 * churned_customers / total_customers,
        2
    ) AS churn_rate

FROM customer_segments

WHERE total_customers >= 30

ORDER BY churn_rate DESC;

-- 10. rank contract types based on churn rate

WITH contract_churn AS (

    SELECT
        Contract,

        ROUND(
            100.0 * SUM(
                CASE WHEN Churn = 'Yes' THEN 1 ELSE 0 END
            ) / COUNT(*),
            2
        ) AS churn_rate

    FROM customers

    GROUP BY Contract
)

SELECT
    Contract,
    churn_rate,

    RANK() OVER (
        ORDER BY churn_rate DESC
    ) AS churn_rank

FROM contract_churn;



