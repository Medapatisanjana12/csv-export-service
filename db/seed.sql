INSERT INTO users (name,email,country_code,subscription_tier,lifetime_value)
SELECT
    'User' || g,
    'user' || g || '@mail.com',
    CASE WHEN random() < 0.5 THEN 'US' ELSE 'IN' END,
    CASE WHEN random() < 0.3 THEN 'premium' ELSE 'free' END,
    random()*1000
FROM generate_series(1,10000000) g;
