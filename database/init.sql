CREATE DATABASE IF NOT EXISTS bpcl;

USE bpcl;

CREATE TABLE IF NOT EXISTS fuel_data (

    id INT AUTO_INCREMENT PRIMARY KEY,

    petrol INT NOT NULL,

    diesel INT NOT NULL,

    revenue INT NOT NULL,

    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO fuel_data (petrol, diesel, revenue)
VALUES
(
8500,
12300,
475000
);
