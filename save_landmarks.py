import cv2
import mediapipe as mp
import os
import numpy as np

folder_path = 'Outputs'
file_names = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

sorted_list = sorted(file_names, key=lambda x: int(x.split('.')[0]))
print(sorted_list)

with open("landmarks.txt", "a") as f:
    f.write('*' + "\n")


t = 0
for m in sorted_list:
    t = t + 1
    print('Image number: ', t)
    # Load the two images
    image_path='Outputs/'+m
    img1 = cv2.imread(image_path)

    # Define Mediapipe hands object detection
    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils

    hands = mp_hands.Hands(static_image_mode=True, max_num_hands=1, min_detection_confidence=0.2)

    # Detect hands in the reference image
    results1 = hands.process(cv2.cvtColor(img1, cv2.COLOR_BGR2RGB))
    if results1.multi_hand_landmarks:
        landmarks1 = results1.multi_hand_landmarks[0].landmark
        points1 = np.array([[lm.x, lm.y, lm.z] for lm in landmarks1])

        for num, hand in enumerate(results1.multi_hand_landmarks):
            # print(hand)
            mp_drawing.draw_landmarks(img1, hand, mp_hands.HAND_CONNECTIONS,
                                      mp_drawing.DrawingSpec(color=(121, 22, 76), thickness=2, circle_radius=4),
                                      mp_drawing.DrawingSpec(color=(250, 44, 250), thickness=2, circle_radius=2),
                                      )
    else:
        print('No detection of reference hand')

    #cv2.imshow('output',img1)
    output_path='Modified/'+str(t)+'.jpg'

    # global points1

    # Open the file for writing
    with open("landmarks.txt", "a") as f:
        # f.write('*' + "\n")
        # f.write(str(t) + "\n")
        f.write(str(points1) + "\n")
        f.write('*' + "\n")

    # Save the image to a file
    cv2.imwrite(output_path, img1)
    cv2.destroyAllWindows()

print('Done!!!!!!!!!!!!!!!')