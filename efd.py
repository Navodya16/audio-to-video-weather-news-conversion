import cv2
import mediapipe as mp
import numpy as np
import math
# from google.colab.patches import cv2_imshow
def efd(image_path,min_detection_confidence_input):
    direction = ''
    # Initialize MediaPipe hand tracking module
    hands = mp.solutions.hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=min_detection_confidence_input)

    # Initialize video capture from default webcam
    # cap = cv2.VideoCapture(1)

    # while True:
    #     # Read a frame from the video capture
    #     ret, frame = cap.read()

    frame = cv2.imread(image_path)

    # Process the frame with MediaPipe hand tracking
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(frame)
    if results.multi_hand_landmarks:
        # Obtain hand landmarks
        hand_landmarks = results.multi_hand_landmarks[0]

        # Compute thumb direction
        thumb_tip = np.array([hand_landmarks.landmark[mp.solutions.hands.HandLandmark.INDEX_FINGER_MCP].x,
                              hand_landmarks.landmark[mp.solutions.hands.HandLandmark.INDEX_FINGER_MCP].y,
                              hand_landmarks.landmark[mp.solutions.hands.HandLandmark.INDEX_FINGER_MCP].z])
        thumb_base = np.array([hand_landmarks.landmark[mp.solutions.hands.HandLandmark.WRIST].x,
                                hand_landmarks.landmark[mp.solutions.hands.HandLandmark.WRIST].y,
                                hand_landmarks.landmark[mp.solutions.hands.HandLandmark.WRIST].z])
        thumb_direction = thumb_tip - thumb_base

        thumb_x_dir = thumb_direction[0] #direction coordinate(x)
        thumb_y_dir = thumb_direction[1] #direction coordinate(y)
        thumb_z_dir = thumb_direction[2] #direction coordinate(z)

        thumb_x_angle = math.degrees(math.atan2(thumb_y_dir, thumb_x_dir))
        thumb_y_angle = math.degrees(math.atan2(thumb_z_dir, thumb_y_dir))
        thumb_z_angle = math.degrees(math.atan2(thumb_x_dir, thumb_z_dir))

        # Draw thumb direction vector and angles on frame
        mp_drawing = mp.solutions.drawing_utils
        mp_drawing.draw_landmarks(frame, hand_landmarks, mp.solutions.hands.HAND_CONNECTIONS)
        thumb_tip_px = mp_drawing._normalized_to_pixel_coordinates(thumb_tip[0], thumb_tip[1], frame.shape[1],
                                                                    frame.shape[0])
        thumb_base_px = mp_drawing._normalized_to_pixel_coordinates(thumb_base[0], thumb_base[1], frame.shape[1],
                                                                    frame.shape[0])

        if thumb_tip_px is not None and thumb_base_px is not None:
            cv2.arrowedLine(frame, tuple(thumb_base_px), tuple(thumb_tip_px), (255, 0, 0), thickness=2)



        if -112.5 <= thumb_x_angle < -40.5:
            direction = ''
        elif -40.5 <= thumb_x_angle < -22.5:
            direction = ''
        elif -22.5 <= thumb_x_angle < 22.5:
            direction = ''
        elif 22.5 <= thumb_x_angle < 67.5:
            direction = ''
        elif 67.5 <= thumb_x_angle < 112.5:
            direction = ''
        elif 112.5 <= thumb_x_angle < 157.5:
            direction = ''
        elif -157.5 <= thumb_x_angle <= -112.5 :
            direction = ''
        else:
            direction = ''

        cv2.putText(frame, f'Direction: {direction}', (10, 120), cv2.FONT_HERSHEY_SIMPLEX, 1,(0, 255, 255), 2, cv2.LINE_AA)

    # Display the frame

    # cv2.imshow('output',cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))

        # # Check for key press to exit
    # cv2.waitKey(1000)


    hands.close()
    return direction
# cap.release()
# cv2.destroyAllWindows()
