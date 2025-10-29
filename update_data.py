import psycopg2
def update_teacher_id():
    conn = psycopg2.connect(
        dbname = "WSR lab",
        user = "postgres",
        password = "hoangght1462004",
        host = "localhost",
        port = "5433"
        )
    cur = conn.cursor()
    cur.execute("""
    WITH updated_teacher AS (
        SELECT teacher_id, 
        ROW_NUMBER() OVER (ORDER BY teacher_id) AS new_teacher_id
        FROM teacher
    )
    UPDATE teacher
    SET teacher_id = updated_teacher.new_teacher_id
    FROM updated_teacher
    WHERE teacher.teacher_id = updated_teacher.teacher_id;
""")
    conn.commit()
    cur.close()
    conn.close()

def update_student_id():
    conn = psycopg2.connect(
        dbname = "WSR lab",
        user = "postgres",
        password = "hoangght1462004",
        host = "localhost",
        port = "5433"
        )
    cur = conn.cursor()
    cur.execute("""
    WITH updated_students AS (
        SELECT student_id, 
        ROW_NUMBER() OVER (ORDER BY student_id) AS new_student_id
        FROM student
    )
    UPDATE student
    SET student_id = updated_students.new_student_id
    FROM updated_students
    WHERE student.student_id = updated_students.student_id;
""")
    conn.commit()
    cur.close()
    conn.close()


