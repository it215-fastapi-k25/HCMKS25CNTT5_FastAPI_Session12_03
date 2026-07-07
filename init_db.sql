CREATE DATABASE IF NOT EXISTS logistics_db;

USE logistics_db;

CREATE TABLE IF NOT EXISTS shipments (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tracking_code VARCHAR(50) NOT NULL UNIQUE,
    receiver_name VARCHAR(100) NOT NULL,
    delivery_address VARCHAR(255) NOT NULL
);

DELETE FROM shipments WHERE id IN (1, 2, 3);

INSERT INTO shipments (id, tracking_code, receiver_name, delivery_address) VALUES
(1, 'VN0001', 'Nguyen Van A', 'Da Nang'),
(2, 'VN0002', 'Tran Thi B', 'Hue'),
(3, 'VN0003', 'Le Van C', 'Ho Chi Minh');

SELECT * FROM shipments;
