import re
import psycopg2

def check_name(name):
    if len(name) > 0 and re.match("^[\u00C0-\u1EF9a-zA-Z\s]+$", name):
        return True
    else:
        return False
    
def check_mssv(mssv):
    if mssv.isdigit() and len(mssv) >= 8 and len(mssv) <= 9:
        try:
            conn = psycopg2.connect(
                dbname = "WSR lab",
                user = "postgres",
                password = "hoangght1462004",
                host = "localhost",
                port = "5433"
            )
            cur = conn.cursor()
            cur.execute("SELECT student_code FROM student WHERE student_code = %s", (mssv,))
            result = cur.fetchone()
            if result:
                return False
            else:
                return True
        except Exception as e:
            print(f"Đã có lỗi xảy ra: {e}")

    else:
        return False
    
def check_name_teacher(name):
    id_teacher = None
    if len(name) > 0 and re.match("^[\u00C0-\u1EF9a-zA-Z\s]+$", name):
        try:
            conn = psycopg2.connect(
                dbname = "WSR lab",
                user = "postgres",
                password = "hoangght1462004",
                host = "localhost",
                port = "5433"
            )
            cur = conn.cursor()
            cur.execute("SELECT teacher_name FROM teacher WHERE teacher_name = %s", (name,))
            result = cur.fetchone()
            if result:
                return True
            else:
                return False
        except Exception as e:
            print(f"Đã có lỗi xảy ra: {e}")
    else:
        return False

def check_course(course):
    if len(course) == 3 and course[0].isalpha() and course[1].isdigit() and course[2].isdigit():
        a = int(course[1])  
        b = int(course[2])  
        if 'K' == course[0] and 5 < a < 8 and 0 <= b <= 9:
            return True
        else:
            return False
    else:
        return False

def check_number_student():
    try:
        conn = psycopg2.connect(
            dbname = "WSR lab",
            user = "postgres",
            password = "hoangght1462004",
            host = "localhost",
            port = "5433"
        )
        cur = conn.cursor()
        cur.execute(
            "SELECT EXISTS (SELECT 1 FROM student LIMIT 1);"
        )
        results = cur.fetchone()
        return results
    except Exception as e:
        print(f"Đã có lỗi xảy ra: {e}")

    