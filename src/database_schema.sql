-- Star Schema Design for Daxwell Operational Supply Chain Analytics

CREATE TABLE IF NOT EXISTS dim_suppliers (
    supplier_id VARCHAR(50) PRIMARY KEY,
    supplier_name VARCHAR(100),
    risk_score FLOAT
);

CREATE TABLE IF NOT EXISTS dim_products (
    product_id VARCHAR(50) PRIMARY KEY,
    product_name VARCHAR(100),
    category VARCHAR(50),
    base_cost DECIMAL(10, 2)
);

CREATE TABLE IF NOT EXISTS fact_operational_orders (
    order_id VARCHAR(50) PRIMARY KEY,
    product_id VARCHAR(50) REFERENCES dim_products(product_id),
    supplier_id VARCHAR(50) REFERENCES dim_suppliers(supplier_id),
    quantity_ordered INT,
    unit_price DECIMAL(10, 2),
    shipping_delay_days INT,
    order_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Analytical View for Price & Delay Anomalies
CREATE OR REPLACE VIEW v_operational_anomalies AS
WITH CalculatedMetrics AS (
    SELECT 
        f.order_id,
        f.product_id,
        p.product_name,
        f.supplier_id,
        s.supplier_name,
        f.unit_price,
        p.base_cost,
        f.shipping_delay_days,
        f.order_date,
        ROUND(CAST((f.unit_price - p.base_cost) / p.base_cost * 100 AS NUMERIC), 2) AS price_variance_pct
    FROM fact_operational_orders f
    JOIN dim_products p ON f.product_id = p.product_id
    JOIN dim_suppliers s ON f.supplier_id = s.supplier_id
)
SELECT * 
FROM CalculatedMetrics 
WHERE price_variance_pct > 15.00 OR shipping_delay_days >= 5;
