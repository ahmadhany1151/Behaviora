CREATE TABLE IF NOT EXISTS train_data (
    customer_id             TEXT    NOT NULL,
    category                INTEGER NOT NULL,
    cat_freq_log            REAL    NOT NULL,
    cat_spend_share         REAL    NOT NULL,
    cat_recency_months      REAL    NOT NULL,
    overall_days_log        REAL    NOT NULL,
    cadence_mean            REAL    NOT NULL,
    cadence_std             REAL    NOT NULL,
    spend_velocity_30d_180d REAL    NOT NULL,
    cat_avg_price           REAL    NOT NULL,
    cat_online_ratio        REAL    NOT NULL,
    cust_distinct_cats      INTEGER NOT NULL,
    cust_online_ratio       REAL    NOT NULL,
    cust_age                REAL    NOT NULL,
    club_status_code        INTEGER NOT NULL,
    news_freq_code          INTEGER NOT NULL,
    target                  INTEGER NOT NULL CHECK (target IN (0, 1)),
    PRIMARY KEY (customer_id, category)
);

CREATE INDEX IF NOT EXISTS idx_train_category ON train_data(category);
CREATE INDEX IF NOT EXISTS idx_train_target ON train_data(target);