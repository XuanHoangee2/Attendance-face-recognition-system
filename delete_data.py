import psycopg2
from update_data import update_teacher_id,update_student_id
def delete_all_student():
    conn = psycopg2.connect(
        dbname = "WSR lab",
        user = "postgres",
        password = "hoangght1462004",
        host = "localhost",
        port = "5433"
    )
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM student;"
        "SELECT setval('student_student_id_seq', 1,false);"
        )
    conn.commit()
    print("Đã xoá hết dữ liệu học sinh")
    cur.close()
    conn.close()

def delete_all_teacher():
    conn = psycopg2.connect(
        dbname = "WSR lab",
        user = "postgres",
        password = "hoangght1462004",
        host = "localhost",
        port = "5433"
    )
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM teacher;"
        "SELECT setval('teacher_teacher_id_seq', 1,false);"
    )
    conn.commit()
    print("Đã xoá hết dữ liệu giáo viên")
    cur.close()
    conn.close()

def delete_teacher(teacher_id):
    conn = psycopg2.connect(
        dbname = "WSR lab",
        user = "postgres",
        password = "hoangght1462004",
        host = "localhost",
        port = "5433"
        )
    cur = conn.cursor()
    cur.execute("DELETE FROM teacher WHERE teacher_id = %s;", (teacher_id,))
    conn.commit()
    print(f"Đã xóa giáo viên có id = {teacher_id}")
    cur.close()
    conn.close()
    update_student_id()

def delete_student_mssv(mssv):
    conn = psycopg2.connect(
        dbname = "WSR lab",
        user = "postgres",
        password = "hoangght1462004",
        host = "localhost",
        port = "5433"
        )
    cur = conn.cursor()
    cur.execute("DELETE FROM student WHERE student_code = %s;", (mssv,))
    conn.commit()
    print(f"Đã xóa người có MSSV = {mssv}")
    cur.close()
    conn.close()
    update_student_id()

def delete_all_embedding():
    conn = psycopg2.connect(
        dbname = "WSR lab",
        user = "postgres",
        password = "hoangght1462004",
        host = "localhost",
        port = "5433"
    )
    cur = conn.cursor()
    cur.execute(
        "DELETE FROM student_embedding;"
        )
    conn.commit()
    print("Đã xoá hết embedding học sinh")
    cur.close()
    conn.close()

# print("heloo")
# mssv = input("Muốn xoá sổ ai???: ")
# delete_student_mssv(mssv)
# delete_all_student()
# delete_all_embedding()
# delete_all_teacher()