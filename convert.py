def mediapipe_to_face_recognition_bbox(bboxc, image_width, image_height):
    x = int(bboxc.xmin * image_width)
    y = int(bboxc.ymin * image_height)
    w = int(bboxc.width * image_width)
    h = int(bboxc.height * image_height)

    # Chuyển đổi thành (top, right, bottom, left)
    top = y
    right = x + w
    bottom = y + h
    left = x

    return (top, right, bottom, left)