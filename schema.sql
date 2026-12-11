DROP TABLE IF EXISTS transfers;
DROP TABLE IF EXISTS recipients;
DROP TABLE IF EXISTS customers;
CREATE TABLE customers(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    phone VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE recipients(
   id INTEGER PRIMARY KEY AUTOINCREMENT, 
   customer_id INTEGER NOT NULL REFERENCES customers(id),
   full_name VARCHAR (100) NOT NULL,
   phone VARCHAR(20) NOT NULL,
   country VARCHAR (50) NOT NULL,
   created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);
CREATE TABLE transfers(
   id INTEGER PRIMARY KEY AUTOINCREMENT,  
   customer_id INTEGER NOT NULL REFERENCES customers(id),
   recipient_id INTEGER NOT NULL REFERENCES recipients(id),
   amount DECIMAL(10,2) NOT NULL CHECK(amount >=10 AND amount <=1000),
   fee Decimal(10,2) NOT NULL CHECK(fee >=2),
   total DECIMAL(10,2)  NOT NULl,
   status VARCHAR(20) NOT NULL DEFAULT 'PENDING'
   CHECK(status IN ('PENDING', 'PAID', 'FAILED','CANCELLED')),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
--sample data
INSERT INTO customers(full_name, email, phone) VALUES
('John Doe', 'john.doe@example.com', '123-456-7890'),
('Nicola Chineka', 'nick@gmail.com', '987-654-3210'),
('Jane Smith', 'jane.smith@example.com', '555-123-4567');

INSERT INTO recipients (customer_id, full_name, phone, country) VALUES
(1, 'Mama Chineka','+263782723171', 'Zimbabwe'),
(1, 'Tariro Chacha', '+263773536123', ' South Africa'),
(2, 'Farai Moyo', '+263786979266', 'Botswana'),
(3, 'April West', '+263785479266', 'Malawi');


-- 10 TRANSFERS
INSERT INTO transfers (customer_id, recipient_id, amount, fee, total, status, created_at) VALUES
(1, 1, 100.00, 3.00, 103.00, 'PAID', CURRENT_TIMESTAMP),
(1, 2, 10.00, 2.00, 12.00, 'PAID', CURRENT_TIMESTAMP),
(1, 1, 66.67, 2.00, 68.67, 'PENDING', datetime('now', '-3 hours')), -- Older than 1 hr
(2, 3, 200.00, 6.00, 206.00, 'PAID', CURRENT_TIMESTAMP),
(2, 3, 50.00, 2.00, 52.00, 'FAILED', CURRENT_TIMESTAMP),
(2, 3, 1000.00, 30.00, 1030.00, 'PENDING', datetime('now', '-30 minutes')), -- NOT older than 1 hr
(3, 4, 150.00, 4.50, 154.50, 'PAID', CURRENT_TIMESTAMP),
(3, 4, 75.00, 2.25, 77.25, 'CANCELLED', CURRENT_TIMESTAMP),
(3, 4, 66.00, 2.00, 68.00, 'PENDING', datetime('now', '-2 hours')), -- Older than 1 hr
(1, 2, 120.00, 3.60, 123.60, 'PENDING', datetime('now', '-4 hours')); -- Older than 1 hr
