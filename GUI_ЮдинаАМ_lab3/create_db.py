import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_FILE = BASE_DIR / "company.db"

def main():
    if DB_FILE.exists():
        print(f"Файл уже существует: {DB_FILE}. Удалите его, если хотите пересоздать.")
        return

    with sqlite3.connect(DB_FILE) as conn:
        conn.executescript("""
            CREATE TABLE departments (
                id INTEGER PRIMARY KEY,
                dept_name TEXT NOT NULL
            );
            
            CREATE TABLE employees (
                id INTEGER PRIMARY KEY,
                full_name TEXT NOT NULL,
                department_id INTEGER NOT NULL,
                position TEXT NOT NULL,
                FOREIGN KEY(department_id) REFERENCES departments(id)
            );
            
            CREATE TABLE salaries (
                employee_id INTEGER NOT NULL,
                month TEXT NOT NULL,
                amount REAL NOT NULL,
                FOREIGN KEY(employee_id) REFERENCES employees(id)
            );
            
            CREATE INDEX idx_emp_position ON employees(position);
            
            INSERT INTO departments (dept_name) VALUES
                ('Разработка'),
                ('Маркетинг'),
                ('Бухгалтерия');
                
            INSERT INTO employees (full_name, department_id, position) VALUES
                ('Сидоров Алексей', 1, 'Senior Python Developer'),
                ('Кузнецова Ольга', 1, 'QA Engineer'),
                ('Морозов Дмитрий', 2, 'Marketing Manager'),
                ('Волкова Екатерина', 3, 'Главный бухгалтер');
                
            INSERT INTO salaries (employee_id, month, amount) VALUES
                (1, 'Январь', 150000.00), 
                (2, 'Январь', 90000.00), 
                (3, 'Январь', 110000.00), 
                (4, 'Январь', 120000.00);
        """)
    print(f"База данных компании успешно создана: {DB_FILE}")

if __name__ == "__main__":
    main()