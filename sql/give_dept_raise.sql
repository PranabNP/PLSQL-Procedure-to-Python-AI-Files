CREATE OR REPLACE PROCEDURE give_dept_raise (
  p_emp_id IN employees.employee_id%TYPE,
  p_pct    IN NUMBER
)
IS
  v_dept_name departments.department_name%TYPE;
  v_new_sal   employees.salary%TYPE;
BEGIN
  -- Update the employee's salary and capture the new value
  UPDATE employees 
     SET salary = salary * (1 + p_pct / 100)
   WHERE employee_id = p_emp_id 
  RETURNING salary INTO v_new_sal;

  -- Retrieve the employee's department name
  SELECT d.department_name 
    INTO v_dept_name 
    FROM employees e
    JOIN departments d ON e.department_id = d.department_id 
   WHERE e.employee_id = p_emp_id;

  -- Display the result
  DBMS_OUTPUT.PUT_LINE(v_dept_name || ' -> New Salary: ' || v_new_sal);
END give_dept_raise;
/

-- ============================================================================
-- Test Execution Block
-- ============================================================================
SET SERVEROUTPUT ON;
BEGIN
  give_dept_raise(p_emp_id => 100, p_pct => 10);
END;
/
