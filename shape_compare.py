import cv2
import numpy as np
from scipy.spatial import procrustes
import mediapipe as mp

def handShapeCompare(image_path,min_detection_confidence_input):
    # read the contents of the file into a string
    with open('landmarks.txt', 'r') as f:
        file_str = f.read()

    # split the string by '*'
    array_strs = file_str.split('*')

    img2 = cv2.imread(image_path)

    # Define Mediapipe hands object detection
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils

    hands = mp_hands.Hands(static_image_mode=True, max_num_hands=1, min_detection_confidence=min_detection_confidence_input)

    # Detect hands in the comparison image
    global points2
    results2 = hands.process(cv2.cvtColor(img2, cv2.COLOR_BGR2RGB))
    if results2.multi_hand_landmarks:
        landmarks2 = results2.multi_hand_landmarks[0].landmark
        points2 = np.array([[lm.x, lm.y, lm.z] for lm in landmarks2])
    else: #if not detect the hand
        print('No detection of comparison hand')

    hamnosysSymbols=["","","","","","","","","","","","","","","","","","","",""]

    similarity_scores = []
    t = 0
    for array_str in array_strs:
        # skip any empty strings
        if not array_str.strip():
            continue
        else:
            t = t + 1

            #replace newlines with no space
            array_str=array_str.replace('\n', '')

            # remove the square brackets and split the string into individual values
            input_str = array_str.replace('[', '').replace(']', '')
            input_list = input_str.split()

            # convert the list of strings to a NumPy array of floats
            float_arr = np.array([float(val) for val in input_list])

            # reshape the 1-dimensional array to a 2-dimensional array
            points1 = float_arr.reshape((21, 3))

            mtx1, mtx2, disparity = procrustes(points1, points2)
            similarity = 1 - disparity
            similarity_scores.append(similarity)
            # print(t, similarity)

    #Get the best match hand
    max_val = max(similarity_scores)
    max_index = similarity_scores.index(max_val)
    hShape=hamnosysSymbols[max_index]
    return hShape


# print('Most matching Image: ',max_index+1)
# print('2n Most matching Image: ',second_max_value_index+1)