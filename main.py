import cv2 as cv
import mediapipe as mp
import numpy as np
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

## creating Hand Landmarker
base_options = python.BaseOptions(model_asset_path="hand_landmarker.task")
options = vision.HandLandmarkerOptions( base_options=base_options, num_hands=2,running_mode=vision.RunningMode.VIDEO)
hand_landmarker = vision.HandLandmarker.create_from_options(options)

## Open Webcam
capture = cv.VideoCapture(0)
frame_timestamp = 0

while True:
    ret, frame = capture.read()

    if not ret:
        print("No webcam found")
        break
    frame=cv.flip(frame,1)

    rgb = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

    ## Converting to MediaPipe image
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)

    ## Detect Hands
    result = hand_landmarker.detect_for_video(mp_image, frame_timestamp)
    frame_timestamp += 1

    ## Initializing the finger count
    fingers = 0

    ## Landmarks coordinate
    if result.hand_landmarks:
        for hand_index, hand_landmarks in enumerate(result.hand_landmarks):

            ## Checking if it is right/left hand
            handedness = result.handedness[hand_index][0].category_name
            wrist = hand_landmarks[0]

            ## Fingertip landmark  (for calculating the distance between tip and wrist)
            tip_landmarks = [4, 8, 12, 16, 20]   
            distances = {}

            point1 = np.array([wrist.x, wrist.y, wrist.z])

            ## Calculating distances for each fingertip
            for tip in tip_landmarks:

                fingertip = hand_landmarks[tip]
                point2 = np.array([fingertip.x, fingertip.y, fingertip.z])

                distance = np.linalg.norm(point1 - point2)
                distances[tip] = distance
                print(f"Hand {handedness} | Landmark {tip} distance: {distance:.4f}")

            ## converting landmarks to pixels
            h,w,c=frame.shape
            for landmark in hand_landmarks:
                x=int(landmark.x * w)
                y=int(landmark .y *h)
                cv.circle(frame,(x,y),3,(0,0,255),-1)

                ## wrist position
                wrist=hand_landmarks[0]
                wrist_x=int(wrist.x *w)
                wrist_y=int(wrist.y *h)

            ## Comparing distances for the four fingers (got this value by (open finger distance+close finger distance/2) )
            thresholds = {
                8: 0.65,
                12: 0.65,
                16: 0.60,
                20: 0.55
            }

            for tip, threshold in thresholds.items():
                if distances[tip] < threshold:
                    print(f"{handedness} hand | Finger {tip} closed")
                else:
                    fingers += 1
                    print(f"{handedness} hand | Finger {tip} opened")

    cv.putText(frame,f"Fingers: {fingers}",(200,150),cv.FONT_HERSHEY_COMPLEX,1,(160,255,120),1)

    print(f"Total fingers: {fingers}")            


    cv.imshow('Finger counting', frame)

    if cv.waitKey(1) & 0xFF == ord('d'):
        break

capture.release()
hand_landmarker.close()
cv.destroyAllWindows()
