DROP DATABASE IF EXISTS hr_reports;
CREATE DATABASE hr_reports;
USE hr_reports;

CREATE TABLE departments (
  department_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE employees (
  employee_id INT AUTO_INCREMENT PRIMARY KEY,
  first_name VARCHAR(50) NOT NULL,
  last_name VARCHAR(50) NOT NULL,
  department_id INT NOT NULL,
  FOREIGN KEY (department_id) REFERENCES departments(department_id)
);

CREATE TABLE employment_periods (
  period_id INT AUTO_INCREMENT PRIMARY KEY,
  employee_id INT NOT NULL,
  hire_date DATE NOT NULL,
  termination_date DATE NULL,
  FOREIGN KEY (employee_id) REFERENCES employees(employee_id),
  UNIQUE (employee_id, hire_date),
  CHECK (termination_date IS NULL OR termination_date >= hire_date)
);

CREATE TABLE document_types (
  document_type_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(100) NOT NULL UNIQUE,
  is_required BOOLEAN NOT NULL
);

CREATE TABLE employee_documents (
  document_id INT AUTO_INCREMENT PRIMARY KEY,
  employee_id INT NOT NULL,
  document_type_id INT NOT NULL,
  status ENUM('Pending', 'Signed', 'Declined') NOT NULL DEFAULT 'Pending',
  due_date DATE NOT NULL,
  signed_date DATE NULL,
  expiration_date DATE NULL,
  FOREIGN KEY (employee_id) REFERENCES employees(employee_id),
  FOREIGN KEY (document_type_id) REFERENCES document_types(document_type_id)
);
