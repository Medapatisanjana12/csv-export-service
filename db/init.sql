CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    signup_date TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP,
    country_code CHAR(2) NOT NULL,
    subscription_tier VARCHAR(50) DEFAULT 'free',
    lifetime_value NUMERIC(10,2) DEFAULT 0.00
);

CREATE INDEX idx_users_country ON users(country_code);
CREATE INDEX idx_users_subscription ON users(subscription_tier);
CREATE INDEX idx_users_ltv ON users(lifetime_value);
