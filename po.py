import math
import cv2
import mediapipe as mp


def palmOri(image_path,min_detection_confidence_input):
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(static_image_mode=True, min_detection_confidence=min_detection_confidence_input)

    # Flip the frame horizontally for a mirror effect
    frame = cv2.imread(image_path)

    # Convert the frame to RGB format
    image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)



    # Detect hand landmarks
    results = hands.process(image)
    palm_direction = ''
    if results.multi_hand_landmarks:
        for idx, hand_landmarks in enumerate(results.multi_hand_landmarks):
            # Get landmarks 0-5 and 0-17
            landmark_0 = hand_landmarks.landmark[0]
            landmark_5 = hand_landmarks.landmark[5]
            landmark_17 = hand_landmarks.landmark[17]

            # Calculate the vectors from landmark 0 to 5 and from landmark 0 to 17
            vector_0_to_5 = [landmark_5.x - landmark_0.x, landmark_5.y - landmark_0.y, landmark_5.z - landmark_0.z]
            vector_0_to_17 = [landmark_17.x - landmark_0.x, landmark_17.y - landmark_0.y, landmark_17.z - landmark_0.z]

            # Calculate the dot product and the magnitudes of the vectors
            dot_product = sum([vector_0_to_5[i] * vector_0_to_17[i] for i in range(3)])
            magnitude_0_to_5 = math.sqrt(sum([vector_0_to_5[i] ** 2 for i in range(3)]))
            magnitude_0_to_17 = math.sqrt(sum([vector_0_to_17[i] ** 2 for i in range(3)]))

            # Calculate the angle between the two vectors in degrees
            angle_in_radians = math.acos(dot_product / (magnitude_0_to_5 * magnitude_0_to_17))
            angle_in_degrees = math.degrees(angle_in_radians)

            # Get handedness information
            handedness = results.multi_handedness[idx].classification[0].label
            if handedness == "Left":
                # Check if palm is up or down
                if landmark_5.x < landmark_17.x and angle_in_degrees > 28:
                    palm_direction = ""
                elif landmark_5.x > landmark_17.x and angle_in_degrees > 25:
                    palm_direction = ""
                elif landmark_5.x > landmark_17.x and angle_in_degrees > 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x > landmark_17.x and angle_in_degrees <= 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x < landmark_17.x and angle_in_degrees > 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x > landmark_17.x and angle_in_degrees > 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x > landmark_17.x and angle_in_degrees <= 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x < landmark_17.x and angle_in_degrees > 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                hand = "left"
            else:
                # Check if palm is up or down
                if landmark_5.x > landmark_17.x and angle_in_degrees > 28:
                    palm_direction = ""
                elif landmark_5.x < landmark_17.x and angle_in_degrees > 25:
                    palm_direction = ""
                elif landmark_5.x < landmark_17.x and angle_in_degrees > 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x < landmark_17.x and angle_in_degrees <= 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x > landmark_17.x and angle_in_degrees > 23 and landmark_5.z > landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x < landmark_17.x and angle_in_degrees > 23 and landmark_5.z < landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x < landmark_17.x and angle_in_degrees <= 23 and landmark_5.z < landmark_17.z:
                    palm_direction = ""
                elif landmark_5.x > landmark_17.x and angle_in_degrees > 23 and landmark_5.z < landmark_17.z:
                    palm_direction = ""
                hand = "right"

    return palm_direction
