import cv2
import mediapipe as mp
import numpy as np
import math
# from google.colab.patches import cv2_imshow

def handLocation(image_path,min_detection_confidence_input):
    hamnosysLocation = ''
    # Load the image
    image = cv2.imread(image_path)

    # Convert the image to RGB format
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    # Create a MediaPipe Pose object
    mp_pose = mp.solutions.pose

    # Create a MediaPipe Hands object
    mp_hands = mp.solutions.hands

    # Create pose and hand landmark models
    pose_landmarks = mp_pose.Pose(static_image_mode=True, min_detection_confidence=min_detection_confidence_input)
    hand_landmarks = mp_hands.Hands(static_image_mode=True, min_detection_confidence=min_detection_confidence_input)

    # Process the image and detect pose landmarks
    pose_results = pose_landmarks.process(image_rgb)

    # Process the image and detect hand landmarks
    hand_results = hand_landmarks.process(image_rgb)

    # Initialize MediaPipe Face Detection and Face Mesh
    mp_face_detection = mp.solutions.face_detection
    mp_face_mesh = mp.solutions.face_mesh

    face_detection = mp_face_detection.FaceDetection()
    face_mesh = mp_face_mesh.FaceMesh(static_image_mode=True, max_num_faces=1, min_detection_confidence=min_detection_confidence_input)

    # Process the image with MediaPipe
    results_detection = face_detection.process(image_rgb)
    results_mesh = face_mesh.process(image_rgb)
    mp_drawing = mp.solutions.drawing_utils
    drawing_spec = mp_drawing.DrawingSpec(thickness=1, circle_radius=1)
    # Draw face mesh landmarks
    if results_mesh.multi_face_landmarks:
        for face_landmarks in results_mesh.multi_face_landmarks:
            # Draw face landmarks on the image
            mp_drawing.draw_landmarks(image, face_landmarks, mp_face_mesh.FACEMESH_TESSELATION, drawing_spec, drawing_spec)

    # Check if pose landmarks were detected
    if pose_results.pose_landmarks is not None:
        # Draw pose landmarks on the image
        mp_drawing = mp.solutions.drawing_utils
        annotated_image = image.copy()
        mp_drawing.draw_landmarks(
            annotated_image,
            pose_results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=mp_drawing.DrawingSpec(color=(0, 255, 0), thickness=2, circle_radius=2),
            connection_drawing_spec=mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2)
        )

    # Check if hand landmarks were detected
    if hand_results.multi_hand_landmarks is not None:
        # Iterate over each detected hand
        for hand_landmark in hand_results.multi_hand_landmarks:
            # Initialize an array to store the landmark coordinates
            landmark_coords = []

            # Draw hand landmarks on the image and store the coordinates
            mp_drawing.draw_landmarks(
                annotated_image,
                hand_landmark,
                mp_hands.HAND_CONNECTIONS,
                landmark_drawing_spec=mp_drawing.DrawingSpec(color=(0, 0, 255), thickness=2, circle_radius=2),
                connection_drawing_spec=mp_drawing.DrawingSpec(color=(255, 0, 0), thickness=2)
            )

            # Iterate over each landmark
            for landmark in hand_landmark.landmark:
                # Get the landmark coordinates
                landmark_x = landmark.x
                landmark_y = landmark.y
                landmark_z = landmark.z

                # Store the landmark coordinates
                landmark_coords.append((landmark_x, landmark_y))

            # Calculate the middle position
            middle_position = np.mean(landmark_coords, axis=0, dtype=np.float64)

            # Draw a circle at the middle position
            # cv2.circle(annotated_image, tuple(middle_position), 5, (0, 255, 0), -1)

            # Calculate distances from middle position to specific pose landmarks
            pose_landmarks = pose_results.pose_landmarks.landmark
            # print(pose_landmarks)
            distances = []
            for index in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 23, 24]:
                pose_landmark = pose_landmarks[index]
                pose_landmark_x = pose_landmark.x
                pose_landmark_y = pose_landmark.y

                # Calculate the Euclidean distance between the middle position and pose landmark
                distance = math.sqrt(
                    (middle_position[0] - pose_landmark_x) ** 2 + (middle_position[1] - pose_landmark_y) ** 2
                )
                distances.append(distance)

                # Draw a line connecting the middle position and pose landmark
                # cv2.line(annotated_image, tuple(middle_position), (pose_landmark_x, pose_landmark_y), (255, 0, 255), 2)

                # Put the distance value as text near the pose landmark
                # cv2.putText(
                #     annotated_image,
                #     f"{distance:.2f}",
                #     (pose_landmark_x, pose_landmark_y),
                #     cv2.FONT_HERSHEY_SIMPLEX,
                #     0.5,
                #     (255, 0, 255),
                #     2,
                #     cv2.LINE_AA,
                # )

            temp_distances = []

            # Print the distances
            # print("Distances:")
            # positions = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 23, 24]
            for i, distance in enumerate(distances):
                temp_distances.append(distance)
                # print(f"Pose Landmark {positions[i]}: {distance}")

            ############################################
            pose_11 = pose_landmarks[11]
            pose_12 = pose_landmarks[12]
            pose_23 = pose_landmarks[23]
            pose_24 = pose_landmarks[24]

            p1_x = pose_11.x + 1 / 6 * (pose_23.x - pose_11.x)
            p1_y = pose_11.y + 1 / 6 * (pose_23.y - pose_11.y)

            p2_x = pose_11.x + 1 / 2 * (pose_23.x - pose_11.x)
            p2_y = pose_11.y + 1 / 2 * (pose_23.y - pose_11.y)

            p3_x = pose_11.x + 5 / 6 * (pose_23.x - pose_11.x)
            p3_y = pose_11.y + 5 / 6 * (pose_23.y - pose_11.y)

            p4_x = pose_12.x + 1 / 6 * (pose_24.x - pose_12.x)
            p4_y = pose_12.y + 1 / 6 * (pose_24.y - pose_12.y)

            p5_x = pose_12.x + 1 / 2 * (pose_24.x - pose_12.x)
            p5_y = pose_12.y + 1 / 2 * (pose_24.y - pose_12.y)

            p6_x = pose_12.x + 5 / 6 * (pose_24.x - pose_12.x)
            p6_y = pose_12.y + 5 / 6 * (pose_24.y - pose_12.y)

            p1x = (p1_x + p4_x) / 2
            p1y = (p1_y + p4_y) / 2
            p2x = (p2_x + p5_x) / 2
            p2y = (p2_y + p5_y) / 2
            p3x = (p3_x + p6_x) / 2
            p3y = (p3_y + p6_y) / 2
            p4x = (pose_23.x + pose_24.x) / 2
            p4y = (pose_23.y + pose_24.y) / 2
            p5x = (pose_11.x + pose_12.x) / 2
            p5y = (pose_11.y + pose_12.y) / 2

            face_landmarks = results_mesh.multi_face_landmarks[0].landmark
            # print(face_landmarks)
            # print(type(face_landmarks))
            # print(len(face_landmarks))
            face_landmark_chin_x = face_landmarks[152].x
            face_landmark_chin_y = face_landmarks[152].y

            face_landmark_cheek_x = face_landmarks[205].x
            face_landmark_cheek_y = face_landmarks[205].y

            face_landmark_eyebrows_x = face_landmarks[8].x
            face_landmark_eyebrows_y = face_landmarks[8].y

            face_landmark_forehead_x = face_landmarks[151].x
            face_landmark_forehead_y = face_landmarks[151].y

            # face_landmark_headtop_x = face_landmarks[10]
            # face_landmark_headtop_y = face_landmarks[10]

            face_landmark_head_x = face_landmarks[10].x
            face_landmark_head_y = face_landmarks[10].y

            distance_chin = math.sqrt(
                (middle_position[0] - face_landmark_chin_x) ** 2 + (middle_position[1] - face_landmark_chin_y) ** 2
            )

            distance_cheek = math.sqrt(
                (middle_position[0] - face_landmark_cheek_x) ** 2 + (middle_position[1] - face_landmark_cheek_y) ** 2
            )

            distance_eyebrows = math.sqrt(
                (middle_position[0] - face_landmark_eyebrows_x) ** 2 + (middle_position[1] - face_landmark_eyebrows_y) ** 2
            )

            distance_forehead = math.sqrt(
                (middle_position[0] - face_landmark_forehead_x) ** 2 + (middle_position[1] - face_landmark_forehead_y) ** 2
            )

            distance_head = math.sqrt(
                (middle_position[0] - face_landmark_head_x) ** 2 + (middle_position[1] - face_landmark_head_y) ** 2
            )

            temp_distances.extend([distance_chin, distance_cheek, distance_eyebrows, distance_forehead, distance_head])

            # print('Pose Landmark chin: ', distance_chin)
            # print('Pose Landmark cheek: ', distance_cheek)
            # print('Pose Landmark eyebrows: ', distance_eyebrows)
            # print('Pose Landmark forehead: ', distance_forehead)
            # print('Pose Landmark head: ', distance_head)

            distance1 = math.sqrt(
                (middle_position[0] - p1x) ** 2 + (middle_position[1] - p1y) ** 2
            )
            distance2 = math.sqrt(
                (middle_position[0] - p2x) ** 2 + (middle_position[1] - p2y) ** 2
            )
            distance3 = math.sqrt(
                (middle_position[0] - p3x) ** 2 + (middle_position[1] - p3y) ** 2
            )
            distance4 = math.sqrt(
                (middle_position[0] - p4x) ** 2 + (middle_position[1] - p4y) ** 2
            )
            distance5 = math.sqrt(
                (middle_position[0] - p5x) ** 2 + (middle_position[1] - p5y) ** 2
            )

            temp_distances.extend([distance1, distance2, distance3, distance4, distance5])

            # print('Pose Landmark p1: ', distance1)
            # print('Pose Landmark p2: ', distance2)
            # print('Pose Landmark p3: ', distance3)
            # print('Pose Landmark p4: ', distance4)
            # print('Pose Landmark p5: ', distance5)

            p_neckx = (p5_x + face_landmark_chin_x) / 2
            p_necky = (p5_y + face_landmark_chin_y) / 2

            distanceNeck = math.sqrt(
                (middle_position[0] - p_neckx) ** 2 + (middle_position[1] - p_necky) ** 2
            )
            # print('Pose Landmark neck: ', distanceNeck)
            temp_distances.append(distanceNeck)

            p_eyesMiddlex = (pose_landmarks[1].x + pose_landmarks[4].x) / 2
            p_eyesMiddley = (pose_landmarks[1].y + pose_landmarks[4].y) / 2

            distanceEyesMiddle = math.sqrt(
                (middle_position[0] - p_eyesMiddlex) ** 2 + (middle_position[1] - p_eyesMiddley) ** 2
            )

            temp_distances.append(distanceEyesMiddle)

            # print('Pose Landmark eyes middle: ', distanceEyesMiddle)

            p_mouthMiddlex = (pose_landmarks[9].x + pose_landmarks[10].x) / 2
            p_mouthMiddley = (pose_landmarks[9].y + pose_landmarks[10].y) / 2

            distanceMouthMiddle = math.sqrt(
                (middle_position[0] - p_mouthMiddlex) ** 2 + (middle_position[1] - p_mouthMiddley) ** 2
            )

            temp_distances.append(distanceMouthMiddle)

            foreheadRightSidex = face_landmarks[69].x
            foreheadRightSidey = face_landmarks[69].y

            foreheadRightTox = face_landmarks[54].x
            foreheadRightToy = face_landmarks[54].y

            distanceforeheadRightTo = math.sqrt(
                (middle_position[0] - foreheadRightTox) ** 2 + (middle_position[1] - foreheadRightToy) ** 2
            )

            distanceforeheadRightSide = math.sqrt(
                (middle_position[0] - foreheadRightSidex) ** 2 + (middle_position[1] - foreheadRightSidey) ** 2
            )
            temp_distances.append(distanceforeheadRightTo)
            temp_distances.append(distanceforeheadRightSide)

            # print('Pose Landmark foreheadRightTo: ', distanceforeheadRightTo)
            # print('Pose Landmark foreheadRightSide: ', distanceforeheadRightSide)

            foreheadLeftSidex = face_landmarks[299].x
            foreheadLeftSidey = face_landmarks[299].y

            foreheadLeftTox = face_landmarks[284].x
            foreheadLeftToy = face_landmarks[284].y

            distanceforeheadLeftTo = math.sqrt(
                (middle_position[0] - foreheadLeftTox) ** 2 + (middle_position[1] - foreheadLeftToy) ** 2
            )

            distanceforeheadLeftSide = math.sqrt(
                (middle_position[0] - foreheadLeftSidex) ** 2 + (middle_position[1] - foreheadLeftSidey) ** 2
            )

            temp_distances.append(distanceforeheadLeftTo)
            temp_distances.append(distanceforeheadLeftSide)

            # print('Pose Landmark foreheadLeftTo: ', distanceforeheadLeftTo)
            # print('Pose Landmark foreheadLeftSide: ', distanceforeheadLeftSide)

            # chin..........
            # Right
            chinRightSidex = face_landmarks[148].x
            chinRightSidey = face_landmarks[148].y

            chinRightTox = face_landmarks[176].x
            chinRightToy = face_landmarks[176].y

            distancechinRightTo = math.sqrt(
                (middle_position[0] - chinRightTox) ** 2 + (middle_position[1] - chinRightToy) ** 2
            )

            distancechinRightSide = math.sqrt(
                (middle_position[0] - chinRightSidex) ** 2 + (middle_position[1] - chinRightSidey) ** 2
            )
            temp_distances.append(distancechinRightTo)
            temp_distances.append(distancechinRightSide)

            # print('Pose Landmark chinRightTo: ', distancechinRightTo)
            # print('Pose Landmark chinRightSide: ', distancechinRightSide)

            # Left
            chinLeftSidex = face_landmarks[377].x
            chinLeftSidey = face_landmarks[377].y

            chinLeftTox = face_landmarks[400].x
            chinLeftToy = face_landmarks[400].y

            distancechinLeftTo = math.sqrt(
                (middle_position[0] - chinLeftTox) ** 2 + (middle_position[1] - chinLeftToy) ** 2
            )

            distancechinLeftSide = math.sqrt(
                (middle_position[0] - chinLeftSidex) ** 2 + (middle_position[1] - chinLeftSidey) ** 2
            )

            temp_distances.append(distancechinLeftTo)
            temp_distances.append(distancechinLeftSide)

            # print('Pose Landmark chinLeftTo: ', distancechinLeftTo)
            # print('Pose Landmark chinLeftSide: ', distancechinLeftSide)

            # cheek left to

            cheekLeftTox = face_landmarks[425].x
            cheekLeftToy = face_landmarks[425].y

            distancecheekLeftTo = math.sqrt(
                (middle_position[0] - cheekLeftTox) ** 2 + (middle_position[1] - cheekLeftToy) ** 2
            )

            temp_distances.append(distancecheekLeftTo)

            # print('Pose Landmark cheekLeftTo: ', distancecheekLeftTo)

            dis1 = math.sqrt(
                (middle_position[0] - p1_x) ** 2 + (middle_position[1] - p1_y) ** 2
            )
            dis2 = math.sqrt(
                (middle_position[0] - p2_x) ** 2 + (middle_position[1] - p2_y) ** 2
            )
            dis3 = math.sqrt(
                (middle_position[0] - p3_x) ** 2 + (middle_position[1] - p3_y) ** 2
            )
            dis4 = math.sqrt(
                (middle_position[0] - p4_x) ** 2 + (middle_position[1] - p4_y) ** 2
            )
            dis5 = math.sqrt(
                (middle_position[0] - p5_x) ** 2 + (middle_position[1] - p5_y) ** 2
            )

            dis6 = math.sqrt(
                (middle_position[0] - p6_x) ** 2 + (middle_position[1] - p6_y) ** 2
            )

            temp_distances.extend([dis1, dis2, dis3, dis4, dis5, dis6])

            # print('Pose Landmark p_1: ', dis1)
            # print('Pose Landmark p_2: ', dis2)
            # print('Pose Landmark p_3: ', dis3)
            # print('Pose Landmark p_4: ', dis4)
            # print('Pose Landmark p_5: ', dis5)
            # print('Pose Landmark p_6: ', dis6)

            # min_distance = min(temp_distances)
            min_index = temp_distances.index(min(temp_distances))
            # min_point = positions[min_index]
            # print('Minimum distance: ', min_distance, min_point)
            # pose_landmark_min_point = pose_landmarks[min_point]
            # pose_landmark_min_point_x = pose_landmark_min_point.x
            # pose_landmark_min_point_y = pose_landmark_min_point.y

            # print(len(temp_distances))

            if min_index == 26:
                hamnosysLocation = ''  # Eyes middle
            elif min_index == 5 or min_index==4:
                hamnosysLocation = ''  # Eyes right closer (first the eye symbol & then the modifier)
            elif min_index == 6:
                hamnosysLocation = ''  # Eyes right away   (first the eye symbol & then the modifier)
            elif min_index == 2 or min_index==1:
                hamnosysLocation = ''  # Eyes left closer (first the modifier symbol & then the eye)
            elif min_index == 3:
                hamnosysLocation = ''  # Eyes left away    (first the modifier symbol & then the eye)
            elif min_index == 27:
                hamnosysLocation = ''  # Mouth middle
            elif min_index == 10:
                hamnosysLocation = ''  # Mouth right closer
            elif min_index == 9:
                hamnosysLocation = ''  # Mouth left closer
            elif min_index == 0:
                hamnosysLocation = ''  # Nose
            elif min_index == 18:
                hamnosysLocation = ''  # Forehead
            elif min_index == 28:
                hamnosysLocation = ''  # forehead away
            elif min_index == 29:
                hamnosysLocation = ''  # forehead closer
            elif min_index == 30:
                hamnosysLocation = ''  # forehead away
            elif min_index == 31:
                hamnosysLocation = ''  # forehead closer
            elif min_index == 19:
                hamnosysLocation = ''  # head
            elif min_index == 15:
                hamnosysLocation = ''  # chin
            elif min_index == 32:
                hamnosysLocation = ''  # chin right away
            elif min_index == 33:
                hamnosysLocation = ''  # chin right closer
            elif min_index == 34:
                hamnosysLocation = ''  # chin left away
            elif min_index == 35:
                hamnosysLocation = ''  # chin left closer
            elif min_index == 25:
                hamnosysLocation = ''  # neck
            elif min_index == 8:
                hamnosysLocation = ''  # ears right closer
            elif min_index == 7:
                hamnosysLocation = ''  # ears left closer
            elif min_index == 16:
                hamnosysLocation = ''  # cheek rigt closer
            elif min_index == 36:
                hamnosysLocation = ''  # cheek left closer
            elif min_index==12:
                hamnosysLocation='' #sholder top right closer
            elif min_index==11:
                hamnosysLocation='' #sholder top left closer
            elif min_index==20:
                hamnosysLocation=''  #sholders
            elif min_index==37:
                hamnosysLocation=''  #sholders left closer
            elif min_index==40:
                hamnosysLocation=''  #sholders right closer
            elif min_index==21:
                hamnosysLocation='' #chest
            elif min_index==38:
                hamnosysLocation=''  #chest left closer
            elif min_index==41:
                hamnosysLocation=''  #chest right closer
            elif min_index==22:
                hamnosysLocation='' #stomach
            elif min_index==39:
                hamnosysLocation=''  #stomach left closer
            elif min_index==42:
                hamnosysLocation=''  #stomach right closer
            elif min_index==23:
                hamnosysLocation='' #below stomach
            elif min_index==14:
                hamnosysLocation='' #below stomach right closer
            elif min_index==13:
                hamnosysLocation='' #below stomach left closer
            else:
                hamnosysLocation=''
    # Save the image
    path = 'AutoHamnosys/finalOutput/' + 'output.jpg'
    cv2.imwrite(path, annotated_image)
    return hamnosysLocation

# # Display the annotated image

# cv2.waitKey(0)
# cv2.destroyAllWindows()
