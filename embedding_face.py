import face_recognition
import cv2
import os
import uuid
import time
import psycopg2
import dlib
from sort.tracker import SortTracker
from fps import FPS
import mediapipe as mp
from ROI import ROI,check,check_ROI
from convert import mediapipe_to_face_recognition_bbox
import numpy as np

conn = psycopg2.connect(
    dbname = "WSR lab", 
    user= "postgres",
    password = "hoangght1462004",
    host = "localhost",
    port = "5433"
)
cur = conn.cursor()

mp_face = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.5)
fps_counter = FPS()
cap = cv2.VideoCapture(0)
tracker = SortTracker(max_age=15, min_hits=3, iou_threshold=0.3)
faces = []
embedding_face = []
filtered_locations = []
flag = True
message = "Unknow"
SKIP_UNKNOWN = set() 
track_id = 0 
count = 0
while True:
    ret, frame = cap.read()
    if not ret:
        break
    ROI(frame)
    fps = fps_counter.update()
    if fps < 10:
        print(fps)
    cv2.putText(frame, f"FPS: {fps:.2f}", (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
    results = mp_face.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)) 
    if results.detections:
        for detection in results.detections:
            bboxc = detection.location_data.relative_bounding_box
            h,w,_ = frame.shape
            w_face = int(bboxc.width*w)
            h_face = int(bboxc.height*h)
            x1_face, y1_face = int(bboxc.xmin*w), int(bboxc.ymin*h)
            x2_face, y2_face = x1_face+ w_face, y1_face + h_face 
            result = check_ROI(x1_face,y1_face,w_face,h_face,x2_face,y2_face)
            if result == True:
                if track_id in SKIP_UNKNOWN:
                    flag = True
                else: 
                    flag = False
                if flag == False:
                    detections = []
                    face_locations = []
                    face_location = mediapipe_to_face_recognition_bbox(bboxc, w, h)
                    face_locations.append(face_location)
                    # face_locations = face_recognition.face_locations(frame)            
                    embedding_face = face_recognition.face_encodings(frame,face_locations)
                    # if len(face_locations) != 0 and len(embedding_face) != 0:    
                    face_str = "[" + ",".join(map(str, embedding_face[0])) + "]"
                    cur.execute("""
                    SELECT student_code
                    FROM student_embedding
                    WHERE embedding <-> %s < 0.6
                    ORDER BY embedding <-> (%s)  
                    LIMIT 1
                    """,(face_str,face_str,))
                    results = cur.fetchone()
                    if results == None:
                        count = 0
                        color_text = (0,0,255)
                        color_rectangle = (0,0,255)
                        track_id = '1'
                        message = "Vui long dang ky khuon mat"
                        SKIP_UNKNOWN.add(track_id)
                    else:
                        count = 0
                        name = results[0]
                        track_id = name
                        color_text = (0,255,0)
                        color_rectangle = (0,255,0)
                        message = name
                        SKIP_UNKNOWN.add(track_id)
            else:
                if track_id in SKIP_UNKNOWN:
                    # count += 1
                    # if count == 30:
                    SKIP_UNKNOWN.remove(track_id)
                    color_text = (0,0,255)
                    color_rectangle = (0,255,255)
                    message = "unknow"
                    # else: 
                    #     pass
                else:
                    count = 0
                    color_text = (0,0,255)
                    color_rectangle = (0,255,255)
                    message = "unknow"
            cv2.putText(frame, str(message), (x1_face, y1_face-10),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, color = color_text, thickness = 2)
            cv2.rectangle(frame, (x1_face, y1_face), (x2_face, y2_face), color=color_rectangle, thickness=3)
            
    cv2.imshow("Face Tracking", frame)
            
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break 
cap.release()
cv2.destroyAllWindows()