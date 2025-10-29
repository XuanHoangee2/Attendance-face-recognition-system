import cv2
roi_left = 200
roi_top = 100
roi_right = 450
roi_bottom = 400
ROI_box = (200, 100, 250, 300)
def ROI(frame):
    cv2.rectangle(frame, (roi_left, roi_top), (roi_right, roi_bottom), (0, 255, 255), 2)

def check(face_locations):
    filtered_locations = []
    for (top, right, bottom, left) in face_locations:
    # Tính trung tâm của bounding box khuôn mặt
        center_x = (left + right) // 2
        center_y = (top + bottom) // 2

    # Nếu trung tâm nằm trong ROI
        if roi_left <= center_x <= roi_right and roi_top <= center_y <= roi_bottom:
            filtered_locations.append((top, right, bottom, left))
    return filtered_locations

def check_ROI(x1_face,y1_face,w_face,h_face,x2_face,y2_face, roi_box= ROI_box, min_coverage=0.75):
    roi_x, roi_y, roi_w, roi_h = roi_box
    face_area = w_face * h_face
    roi_area = roi_h * roi_w

    x_left = max(x1_face, roi_x)
    y_top = max(y1_face, roi_y)
    x_right = min(x2_face, roi_x + roi_w)
    y_bottom = min(y2_face, roi_y + roi_h)

    # if x_right <= x_left or y_bottom <= y_top:
    #     return False  # Không có giao nhau

    intersection_area = (x_right - x_left) * (y_bottom - y_top)
    coverage_ratio = intersection_area / roi_area if roi_area > 0 else 0

    if coverage_ratio >= min_coverage and 1.3 * roi_area >= face_area:
        return True
    else:
        return False
    
