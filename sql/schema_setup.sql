-- Create local copies of the HR sample schema tables for testing DML operations
CREATE TABLE employees AS 
SELECT * FROM hr.employees;

CREATE TABLE departments AS 
SELECT * FROM hr.departments;
