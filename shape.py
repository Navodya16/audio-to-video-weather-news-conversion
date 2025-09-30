import cv2
import numpy as np
from scipy.spatial import procrustes
import mediapipe as mp

def handShape(image_path):
    path_list = ['24.jpg', '25.jpg', '39.jpg', '59.jpg', '60.jpg',
                 '92.jpg', '93.jpg', '111.jpg', '164.jpg']

    sigml_tags = ["", "", "",
                  "", "",
                  "", "",
                  "",
                  ""]

    t = 0
    similarity_scores = []
    for m in path_list:
        t = t + 1
        # print('Image number: ', t)
        # Load the two images
        img1 = cv2.imread(m)
        img2 = cv2.imread(image_path)

        # Define Mediapipe hands object detection
        mp_hands = mp.solutions.hands
        mp_drawing = mp.solutions.drawing_utils

        hands = mp_hands.Hands(static_image_mode=True, max_num_hands=1, min_detection_confidence=0.5)

        # Detect hands in the reference image
        results1 = hands.process(cv2.cvtColor(img1, cv2.COLOR_BGR2RGB))
        if results1.multi_hand_landmarks:
            landmarks1 = results1.multi_hand_landmarks[0].landmark
            points1 = np.array([[lm.x, lm.y, lm.z] for lm in landmarks1])
        else:
            print('No detection of reference hand')

        # Detect hands in the comparison image
        results2 = hands.process(cv2.cvtColor(img2, cv2.COLOR_BGR2RGB))
        if results2.multi_hand_landmarks:
            landmarks2 = results2.multi_hand_landmarks[0].landmark
            points2 = np.array([[lm.x, lm.y, lm.z] for lm in landmarks2])
        else:
            print('No detection of comparison hand')

        # Perform Procrustes analysis to align the hand landmarks
        mtx1, mtx2, disparity = procrustes(points1, points2)

        # Calculate the similarity score between the two images
        similarity = 1 - disparity
        # print(m, similarity)

        similarity_scores.append(similarity)

        # print('************************************')

    max_sim = max(similarity_scores)
    max_index = similarity_scores.index(max(similarity_scores))
    return sigml_tags[max_index]
