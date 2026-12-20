CREATE DATABASE healthcare_fraud_detection;

USE healthcare_fraud_detection;

SHOW DATABASES;

USE healthcare_fraud_detection;

CREATE TABLE claims (

    claim_id VARCHAR(20) PRIMARY KEY,

    patient_ref VARCHAR(50),

    provider_ref VARCHAR(50),

    service_date DATE,

    diagnosis_code VARCHAR(20),

    procedure_code VARCHAR(20),

    billed_amount DECIMAL(10,2),

    number_of_units INT,

    submission_date DATE,

    fraud_flag TINYINT DEFAULT NULL,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

SHOW TABLES;
DESCRIBE claims;