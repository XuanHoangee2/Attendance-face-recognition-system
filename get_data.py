# from deepface import DeepFace
import pickle
import cv2
import psycopg2
from check import check_name,check_mssv,check_name_teacher,check_course,check_number_student
import os
import uuid
import time
import face_recognition

conn = psycopg2.connect(
    dbname = "WSR lab",
    user = "postgres",
    password = "hoangght1462004",
    host = "localhost",
    port = "5433"
)
cur = conn.cursor()
dir_path = os.path.dirname(os.path.realpath(__file__))
BASE_DIR = os.path.join(dir_path, "../data/images")
cur = conn.cursor()
while True:
    name = input("Vui lòng nhập tên sinh viên: ")
    result_check_name = check_name(name)
    if result_check_name == True:
        break
    else:
        print("Sai ký tự - Vui lòng nhập lại tên: ")
while True:
    MSSV = input("Vui lòng nhập mã số sinh viên: ")
    result_check_mssv = check_mssv(MSSV)
    if result_check_mssv == True:
        break
    else:
        print("Sai định dạng hoặc mã số sinh viên bị trùng - Vui lòng nhập lại mã số sinh viên: ")
while True:
    name_teacher = input("Thuộc lab thầy cô nào: ")  
    result_check_name = check_name_teacher(name_teacher)
    if result_check_name == True:
        break
    else:
        print("Nhập sai tên thầy cô - Vui lòng nhập lại tên thầy cô: ")
while True:
    course = input("Sinh viên thuộc khoá bao nhiêu (Kxy - xy là khoá của sinh viên): ")
    result_check_course = check_course(course)
    if result_check_course == True:
        break
    else:
        print("Nhập sai định dạng Kxy - Vui lòng nhập lại đúng định dạng: ")
cur.execute("SELECT teacher_id FROM teacher WHERE teacher_name = %s", (name_teacher,))
id = cur.fetchone()
teacher_id = id
number_student, = check_number_student()
if number_student == True:
    cur.execute(
    "SELECT setval('student_student_id_seq', (SELECT MAX(student_id) FROM student)::integer);"
    )
    conn.commit()
elif number_student == False:
    cur.execute(
        "SELECT setval('student_student_id_seq', 1, false);"
    )
    conn.commit()
cur.execute("""INSERT INTO student (student_code,student_name,student_course,teacher_id) VALUES (%s,%s,%s,%s)""",(MSSV,name,course,teacher_id))
conn.commit()
print("Lưu sinh viên thành công")

#######take photo########
cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    img_num = 5
    if not ret:
        print("Camera error !!!.Please try again")
        break
    else:
        cv2.imshow("Camera", frame)
        if cv2.waitKey(1) & 0xFF == ord("c"):
            folder_path = os.path.join(BASE_DIR, str(MSSV))
            os.mkdir(folder_path)
            for imgNum in range (img_num): 
                ret, frame = cap.read()
                cv2.imshow("Attendance", frame) 
                print('Collecting image {}'.format(imgNum))
                imgName = os.path.join(BASE_DIR,str(MSSV),f'{str(uuid.uuid1())}.jpg')
                cv2.imwrite(imgName,frame)
                # time.sleep(1)
                image = face_recognition.load_image_file(imgName)
                embedding = face_recognition.face_encodings(image)
                embedding_str = "[" + ",".join(map(str, embedding[0])) + "]"
                cur.execute("""
                INSERT INTO student_embedding(student_code, embedding) VALUES (%s,%s)
                """,(MSSV,embedding_str)),
                conn.commit()
                print("Lưu ảnh thành công")
        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Close camera !!!")
            break

#####make folder#########
    
cap.release
cv2.destroyAllWindows()

