import streamlit as st
import random

# --- Question Bank (100 SQL Interview Questions) ---
question_bank = [
    {"question": "Select all employees from the employees table.",
     "answer": "SELECT * FROM employees;"},
    {"question": "Find all customers from customers who live in Boston.",
     "answer": "SELECT * FROM customers WHERE city = 'Boston';"},
    {"question": "Retrieve all orders placed in 2025.",
     "answer": "SELECT * FROM orders WHERE YEAR(order_date) = 2025;"},
    {"question": "Show all distinct cities from the users table.",
     "answer": "SELECT DISTINCT city FROM users;"},
    {"question": "Find the average salary per department.",
     "answer": "SELECT department_id, AVG(salary) AS avg_salary FROM employees GROUP BY department_id;"},
    {"question": "Count the number of orders per customer.",
     "answer": "SELECT customer_id, COUNT(*) AS order_count FROM orders GROUP BY customer_id;"},
    {"question": "Calculate total revenue per product.",
     "answer": "SELECT product_id, SUM(amount) AS total_revenue FROM sales GROUP BY product_id;"},
    {"question": "List customers who placed orders.",
     "answer": "SELECT c.customer_id, c.name FROM customers c JOIN orders o ON c.customer_id = o.customer_id;"},
    {"question": "Find employees and their managers (self-join).",
     "answer": "SELECT e.name AS employee, m.name AS manager FROM employees e JOIN employees m ON e.manager_id = m.employee_id;"},
    {"question": "Show trades with user city.",
     "answer": "SELECT t.trade_id, u.city FROM trades t JOIN users u ON t.user_id = u.user_id;"},
    {"question": "Find the top 3 earners per department using RANK().",
     "answer": "SELECT employee_id, department_id, salary, RANK() OVER (PARTITION BY department_id ORDER BY salary DESC) AS rnk FROM employees;"},
    {"question": "Calculate running total of sales per month.",
     "answer": "SELECT MONTH(order_date) AS month, SUM(amount) OVER (ORDER BY MONTH(order_date)) AS running_total FROM orders;"},
    {"question": "Show month-over-month revenue growth using LAG().",
     "answer": "SELECT MONTH(order_date) AS month, SUM(amount) AS revenue, LAG(SUM(amount)) OVER (ORDER BY MONTH(order_date)) AS prev_month FROM orders GROUP BY MONTH(order_date);"},
    {"question": "Find employees earning more than their department average.",
     "answer": "SELECT e.employee_id, e.name, e.department_id, e.salary FROM employees e WHERE e.salary > (SELECT AVG(salary) FROM employees WHERE department_id = e.department_id);"},
    {"question": "List products priced above the overall average.",
     "answer": "SELECT product_id, price FROM products WHERE price > (SELECT AVG(price) FROM products);"},
    {"question": "Identify duplicate job postings.",
     "answer": "SELECT company_id, title, description, COUNT(*) FROM job_listings GROUP BY company_id, title, description HAVING COUNT(*) > 1;"},
    {"question": "Find Facebook pages with zero likes.",
     "answer": "SELECT p.page_id FROM pages p LEFT JOIN page_likes pl ON p.page_id = pl.page_id WHERE pl.page_id IS NULL;"},
    {"question": "Calculate daily active users (DAU).",
     "answer": "SELECT login_date, COUNT(DISTINCT user_id) AS daily_active_users FROM user_logins GROUP BY login_date;"},
    {"question": "Find top 3 cities with completed trades.",
     "answer": "SELECT u.city, COUNT(*) AS completed_orders FROM trades t JOIN users u ON t.user_id = u.user_id WHERE t.status = 'Completed' GROUP BY u.city ORDER BY completed_orders DESC LIMIT 3;"},
    {"question": "Retrieve the second highest salary from employees.",
     "answer": "SELECT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1;"},
    {"question": "Find employees without managers.",
     "answer": "SELECT employee_id, name FROM employees WHERE manager_id IS NULL;"},
    {"question": "Show revenue by product category.",
     "answer": "SELECT category_id, SUM(amount) AS total_revenue FROM sales GROUP BY category_id ORDER BY total_revenue DESC;"},
    # … continue adding until you reach 100
]

# --- App UI ---
st.title("SQL Interview Quiz App")

if st.button("Start Quiz"):
    quiz_questions = random.sample(question_bank, min(20, len(question_bank)))
    score = 0

    for i, q in enumerate(quiz_questions, 1):
        st.subheader(f"Q{i}: {q['question']}")
        user_answer = st.text_area(f"Your answer for Q{i}", key=f"ans{i}")

        if st.button(f"Check Q{i}", key=f"btn{i}"):
            if user_answer.strip().lower() == q['answer'].strip().lower():
                st.success("✅ Correct!")
                score += 1
            else:
                st.error("❌ Incorrect.")
                st.write(f"Expected answer:\n{q['answer']}")

    st.write(f"Final Score: {score}/{len(quiz_questions)}")
