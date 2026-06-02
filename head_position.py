def calculate_yaw_ratio(left_x, nose_x, right_x):
    left_distance = abs(nose_x - left_x)
    right_distance = abs(right_x - nose_x)

    if right_distance == 0:
        return 0

    return left_distance / right_distance


def calculate_pitch_ratio(forehead_y, nose_y, chin_y):
    face_height = abs(chin_y - forehead_y)
    nose_chin_distance = abs(chin_y - nose_y)

    if face_height == 0:
        return 0

    return nose_chin_distance / face_height


def validate_face_position(yaw_ratio, pitch_ratio):
    yaw_valid = 0.85 <= yaw_ratio <= 1.15
    pitch_valid = 0.40 <= pitch_ratio <= 0.68

    return yaw_valid and pitch_valid