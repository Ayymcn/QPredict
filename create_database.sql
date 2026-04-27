CREATE DATABASE IF NOT EXISTS qpredict;

USE qpredict;

CREATE TABLE IF NOT EXISTS stores (
     id INT auto_increment primary key,
     name VARCHAR(100) NOT NULL,
     area VARCHAR(50) NOT NULL
);

INSERT INTO stores (name, area) VALUES
('Sainsbury''s New Cross Lewisham Way Local', 'New Cross'),
('Tesco Lewisham Way Express', 'New Cross'),
('Tesco Lewisham Superstore', 'Lewisham'),
('ASDA Lewisham', 'Lewisham'),
('Sainsbury''s Lewisham', 'Lewisham'),
('Sainsbury''s Brockley Station Local', 'Brockley'),
('Tesco Deptford High Street', 'Deptford'),
('ASDA Greenwich South Street Express', 'Greenwich'),
('Waitrose New Capital Quay', 'Greenwich'),
('Tesco Greenwich Peninsula Express', 'Greenwich'),
('Sainsbury''s Local Mitre Passage', 'Greenwich'),
('Tesco Queens Road Peckham Express', 'Peckham'),
('Lidl Bugsby''s Way', 'Charlton'),
('Aldi Brocklebank Road', 'Charlton'),
('ASDA Charlton Superstore', 'Charlton'),
('Sainsbury''s Charlton Riverside', 'Charlton'),
('Lidl Lee High Road', 'Lewisham'),
('Lidl Old Kent Road', 'Peckham');


ALTER TABLE stores
ADD column latitude DECIMAL(9, 6),
ADD column longitude DECIMAL(9, 6);

UPDATE stores SET latitude = 51.474800, longitude = -0.039200
WHERE name = 'Sainsbury''s New Cross Lewisham Way Local';

UPDATE stores SET latitude = 51.475600, longitude = -0.037500
WHERE name = 'Tesco Lewisham Way Express';

UPDATE stores SET latitude = 51.464900, longitude = -0.012300
WHERE name = 'Tesco Lewisham Superstore';

UPDATE stores SET latitude = 51.462700, longitude = -0.010900
WHERE name = 'ASDA Lewisham';

UPDATE stores SET latitude = 51.462000, longitude = -0.011500
WHERE name = 'Sainsbury''s Lewisham';

UPDATE stores SET latitude = 51.464500, longitude = -0.036000
WHERE name = 'Sainsbury''s Brockley Station Local';

UPDATE stores SET latitude = 51.478300, longitude = -0.025800
WHERE name = 'Tesco Deptford High Street';

UPDATE stores SET latitude = 51.482600, longitude = 0.009800
WHERE name = 'ASDA Greenwich South Street Express';

UPDATE stores SET latitude = 51.489000, longitude = 0.018200
WHERE name = 'Waitrose New Capital Quay';

UPDATE stores SET latitude = 51.499500, longitude = 0.003200
WHERE name = 'Tesco Greenwich Peninsula Express';

UPDATE stores SET latitude = 51.482900, longitude = -0.001300
WHERE name = 'Sainsbury''s Local Mitre Passage';

UPDATE stores SET latitude = 51.474000, longitude = -0.057400
WHERE name = 'Tesco Queens Road Peckham Express';

UPDATE stores SET latitude = 51.487900, longitude = 0.028900
WHERE name = 'Lidl Bugsby''s Way';

UPDATE stores SET latitude = 51.489300, longitude = 0.023600
WHERE name = 'Aldi Brocklebank Road';

UPDATE stores SET latitude = 51.488100, longitude = 0.029500
WHERE name = 'ASDA Charlton Superstore';

UPDATE stores SET latitude = 51.487800, longitude = 0.028600
WHERE name = 'Sainsbury''s Charlton Riverside';

UPDATE stores SET latitude = 51.457500, longitude = -0.000900
WHERE name = 'Lidl Lee High Road';

UPDATE stores SET latitude = 51.483700, longitude = -0.054800
WHERE name = 'Lidl Old Kent Road';

INSERT INTO stores (name, area) VALUES
('Tesco Express - Bermondsey', 'Bermondsey'),
('Asda - Surrey Quays', 'Bermondsey'),
('Sainsbury''s - Rotherhithe', 'Rotherhithe'),
('Tesco - Greenwich Peninsula', 'Greenwich Peninsula'),
('Morrisons - North Greenwich', 'North Greenwich');

UPDATE stores SET latitude = 51.492330, longitude = -0.064310
WHERE name = 'Tesco Express - Bermondsey';

UPDATE stores SET latitude = 51.494535, longitude = 0.046669
WHERE name = 'Asda - Surrey Quays';

UPDATE stores SET latitude = 51.495800, longitude = -0.063500
WHERE name = 'Sainsbury''s - Rotherhithe';

UPDATE stores SET latitude = 51.501000, longitude = 0.004700
WHERE name = 'Tesco - Greenwich Peninsula';

UPDATE stores SET latitude = 51.509900, longitude = 0.115400
WHERE name = 'Morrisons - North Greenwich';