
CREATE DATABASE IF NOT EXISTS personal_expense_tracker;

USE personal_expense_tracker;


-- 1. CATEGORY TABLE

CREATE TABLE IF NOT EXISTS categories (
    category_id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(50) NOT NULL,
    category_type ENUM('Income', 'Expense') NOT NULL,
    is_active BOOLEAN DEFAULT TRUE,
    UNIQUE (category_name, category_type)
);


-- 2. TRANSACTION TABLE

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id BIGINT AUTO_INCREMENT PRIMARY KEY,
    transaction_date DATE NOT NULL,
    transaction_type ENUM('Income', 'Expense') NOT NULL,
    category_id INT NOT NULL,
    amount DECIMAL(12,2) NOT NULL,
    description VARCHAR(255),
    payment_method VARCHAR(30),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_transaction_amount
    CHECK (amount > 0),

    CONSTRAINT fk_transaction_category
    FOREIGN KEY (category_id)
    REFERENCES categories(category_id)
);


-- 3. BUDGET TABLE

CREATE TABLE IF NOT EXISTS budgets (
    budget_id INT AUTO_INCREMENT PRIMARY KEY,
    budget_month DATE NOT NULL,
    category_id INT NOT NULL,
    budget_amount DECIMAL(12,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT chk_budget_amount
    CHECK (budget_amount > 0),

    CONSTRAINT fk_budget_category
    FOREIGN KEY (category_id)
    REFERENCES categories(category_id),

    UNIQUE (budget_month, category_id)
);


-- 4. INSERT DEFAULT CATEGORIES

INSERT IGNORE INTO categories
(category_name, category_type)
VALUES
('Salary', 'Income'),
('Freelance', 'Income'),
('Other Income', 'Income'),
('Food', 'Expense'),
('Transport', 'Expense'),
('Rent', 'Expense'),
('Shopping', 'Expense'),
('Entertainment', 'Expense'),
('Healthcare', 'Expense'),
('Utilities', 'Expense'),
('Education', 'Expense'),
('Other Expense', 'Expense');
