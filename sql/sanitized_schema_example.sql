CREATE TABLE dim_companies (
company_id SERIAL PRIMARY KEY,
raw_name TEXT NOT NULL,
canonical_name TEXT NOT NULL,
company_type TEXT CHECK (company_type IN ('importer', 'exporter')),
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE dim_hs_codes (
hs_code_id SERIAL PRIMARY KEY,
hs_code TEXT NOT NULL UNIQUE,
chapter TEXT NOT NULL,
category_l1 TEXT,
category_l2 TEXT,
category_l3 TEXT
);

CREATE TABLE dim_units (
unit_id SERIAL PRIMARY KEY,
raw_unit TEXT NOT NULL UNIQUE,
canonical_unit TEXT NOT NULL
);

CREATE TABLE product_keywords (
keyword_id SERIAL PRIMARY KEY,
keyword TEXT NOT NULL,
priority INTEGER NOT NULL DEFAULT 1,
chapter_context TEXT,
category_l1 TEXT,
category_l2 TEXT,
category_l3 TEXT
);

CREATE TABLE fact_shipments (
shipment_id SERIAL PRIMARY KEY,
shipment_date DATE NOT NULL,
exporter_id INTEGER REFERENCES dim_companies(company_id),
importer_id INTEGER REFERENCES dim_companies(company_id),
hs_code_id INTEGER REFERENCES dim_hs_codes(hs_code_id),
unit_id INTEGER REFERENCES dim_units(unit_id),
raw_description TEXT,
quantity NUMERIC,
unit_price_usd NUMERIC,
value_usd NUMERIC,
category_l1 TEXT,
category_l2 TEXT,
category_l3 TEXT,
classification_status TEXT DEFAULT 'unclassified',
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
