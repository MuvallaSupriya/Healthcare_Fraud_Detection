USE healthcare_fraud_detection;

CREATE TABLE prediction_results (

    prediction_id BIGINT AUTO_INCREMENT PRIMARY KEY,

    claim_id VARCHAR(20) NOT NULL,

    predicted_label TINYINT NOT NULL,

    risk_score DECIMAL(5,2),

    model_name VARCHAR(100),

    prediction_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (claim_id)
        REFERENCES claims(claim_id)

);

SHOW TABLES;

DESCRIBE prediction_results;

USE healthcare_fraud_detection;

CREATE TABLE review_actions (

    review_id BIGINT AUTO_INCREMENT PRIMARY KEY,

    claim_id VARCHAR(20) NOT NULL,

    review_status VARCHAR(30) NOT NULL,

    reviewer_comments TEXT,

    review_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (claim_id)
        REFERENCES claims(claim_id)

);

SHOW TABLES;

USE healthcare_fraud_detection;
SELECT * FROM claims;

UPDATE claims
SET billed_amount = 3000.00
WHERE claim_id = 'CLM10002';

SELECT claim_id, billed_amount
FROM claims
WHERE claim_id = 'CLM10002';

SELECT DATABASE();

SELECT COUNT(*) AS total_claims
FROM healthcare_fraud_detection.claims;

SELECT *
FROM healthcare_fraud_detection.claims;

SELECT COUNT(*) AS total_claims
FROM claims;


SELECT * FROM claims;
SELECT COUNT(*) FROM claims;

UPDATE claims
SET billed_amount = 3000.00
WHERE claim_id = 'CLM10002';

SELECT claim_id, billed_amount
FROM claims;

DELETE FROM claims
WHERE claim_id = 'CLM10003';

SELECT * FROM claims;

DELETE FROM claims;

SELECT COUNT(*) AS total_claims
FROM claims;

SELECT * FROM claims;

INSERT INTO claims (
    claim_id, patient_ref, provider_ref,
    service_date, diagnosis_code, procedure_code,
    billed_amount, number_of_units,
    submission_date, fraud_flag
)
VALUES
('CLM10001', 'PAT001', 'PROV001',
 '2026-12-01', 'E11.9', '99213',
 45000.00, 15, '2026-12-06', 1),

('CLM10002', 'PAT002', 'PROV002',
 '2026-12-02', 'I10', '93000',
 3000.00, 2, '2026-12-05', 0),

('CLM10003', 'PAT003', 'PROV001',
 '2026-12-03', 'M25.5', '97110',
 8000.00, 4, '2026-12-08', 0);
 
 SELECT * FROM claims;
 
 INSERT INTO prediction_results
(claim_id, predicted_label, risk_score, model_name)
VALUES
('CLM10001', 1, 0.82040, 'Random Forest'),
('CLM10002', 0, 0.12000, 'Random Forest'),
('CLM10003', 0, 0.08000, 'Random Forest');


SELECT
    c.claim_id,
    c.billed_amount,
    p.predicted_label,
    p.risk_score,
    p.model_name

FROM claims c

INNER JOIN prediction_results p
ON c.claim_id = p.claim_id;

USE healthcare_fraud_detection;

INSERT INTO prediction_results
(claim_id, predicted_label, risk_score, model_name)
VALUES
('CLM10001', 1, 0.82040, 'Random Forest'),
('CLM10002', 0, 0.12000, 'Random Forest'),
('CLM10003', 0, 0.08000, 'Random Forest');



SELECT
    prediction_id,
    claim_id,
    predicted_label,
    risk_score,
    model_name
FROM prediction_results
ORDER BY prediction_id;

DELETE FROM prediction_results
WHERE prediction_id IN (4, 5, 6);

SELECT * FROM prediction_results;

SELECT
    c.claim_id,
    c.billed_amount,
    p.predicted_label,
    p.risk_score,
    p.model_name
FROM claims c
INNER JOIN prediction_results p
ON c.claim_id = p.claim_id;

SELECT
    c.claim_id,
    c.billed_amount,
    p.predicted_label,
    p.risk_score
FROM claims c
LEFT JOIN prediction_results p
ON c.claim_id = p.claim_id;

INSERT INTO claims (
    claim_id, patient_ref, provider_ref,
    service_date, diagnosis_code, procedure_code,
    billed_amount, number_of_units,
    submission_date, fraud_flag
)
VALUES (
    'CLM10004', 'PAT004', 'PROV003',
    '2026-12-04', 'J06.9', '99214',
    5000.00, 2, '2026-12-09', 0
);


SELECT
    c.claim_id,
    c.billed_amount,
    p.predicted_label,
    p.risk_score
FROM claims c
LEFT JOIN prediction_results p
ON c.claim_id = p.claim_id;


SELECT
    c.claim_id,
    c.billed_amount,
    p.predicted_label,
    p.risk_score
FROM claims c
RIGHT JOIN prediction_results p
ON c.claim_id = p.claim_id;

INSERT INTO review_actions
(claim_id, review_status, reviewer_comments)
VALUES
('CLM10001', 'Under Review', 'Unusual billing pattern detected');

SELECT * FROM review_actions;


SELECT
    c.claim_id,
    c.billed_amount,
    p.predicted_label,
    p.risk_score,
    p.model_name,
    r.review_status,
    r.reviewer_comments,
    r.review_date

FROM claims c

LEFT JOIN prediction_results p
    ON c.claim_id = p.claim_id

LEFT JOIN review_actions r
    ON c.claim_id = r.claim_id;
    
 use healthcare_fraud_detection;   
-- check prediction history
SELECT *
FROM prediction_results
WHERE claim_id = 'CLM10001'
ORDER BY prediction_date DESC;

-- check review history
SELECT *
FROM review_actions
WHERE claim_id = 'CLM10001'
ORDER BY review_date DESC;

-- check total record counts
SELECT
    (SELECT COUNT(*) FROM claims) AS total_claims,
    (SELECT COUNT(*) FROM prediction_results) AS total_predictions,
    (SELECT COUNT(*) FROM review_actions) AS total_reviews;
    
-- verify prediction relationships
SELECT
    p.prediction_id,
    p.claim_id,
    c.claim_id AS matching_claim
FROM prediction_results p
LEFT JOIN claims c
ON p.claim_id = c.claim_id;


-- verify review relationships
SELECT
    r.review_id,
    r.claim_id,
    c.claim_id AS matching_claim
FROM review_actions r
LEFT JOIN claims c
ON r.claim_id = c.claim_id; 