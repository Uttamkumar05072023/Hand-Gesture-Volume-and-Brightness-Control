import cv2
import mediapipe as mp
import numpy as np
import screen_brightness_control as sbc
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

try:
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = interface.QueryInterface(IAudioEndpointVolume)
except Exception as e:
    print(f"Error initializing audio control: {e}")

mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands
with mp_hands.Hands(max_num_hands = 2, min_detection_confidence = 0.7, min_tracking_confidence = 0.7) as hands:

    def getDistance(p1,p2,h,w):
        x1,y1 = int(landmarks.landmark[p1].x*w),int(landmarks.landmark[p1].y*h)
        x2,y2 = int(landmarks.landmark[p2].x*w),int(landmarks.landmark[p2].y*h)
        cv2.circle(frame,(x1,y1),10,(255,0,0),cv2.FILLED)
        cv2.circle(frame,(x2,y2),10,(255,0,0),cv2.FILLED)
        cv2.line(frame,(x1,y1),(x2,y2),(0,255,0),3)
        distance = np.sqrt((x2-x1)**2 + (y2-y1)**2)
        return distance

    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        cap = cv2.VideoCapture(1)
    while cap.isOpened():
        r,frame = cap.read()
        if r:
            frame = cv2.flip(frame,1)
            rgb_f = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
            res = hands.process(rgb_f)
            if res.multi_hand_landmarks:
                for landmarks,handedness in zip(res.multi_hand_landmarks,res.multi_handedness):
                    mp_drawing.draw_landmarks(frame,landmarks,mp_hands.HAND_CONNECTIONS)
                    h,w,c = frame.shape
                    if handedness.classification[0].label == "Right":
                        brightness = np.interp(getDistance(4,8,h,w),[10,230],[0,100])
                        try:
                            sbc.set_brightness(int(brightness))
                        except Exception as e:
                            print(f"Brightness error : {e}")
                        cv2.putText(frame, f"Brightness: {int(brightness)}%", (350, 30), cv2.FONT_HERSHEY_PLAIN, 1.9, (0, 0, 255), 2)

                    if handedness.classification[0].label == "Left":
                        vol_scalar = np.interp(getDistance(4,8,h,w), [10, 230], [0.0, 1.0])
                        try:
                            volume.SetMasterVolumeLevelScalar(vol_scalar, None)
                        except Exception as e:
                            print(f"Volume error : {e}")
                        cv2.putText(frame, f"Volume: {int(vol_scalar*100)}%", (10, 30), cv2.FONT_HERSHEY_PLAIN, 2, (0, 0, 255), 2)

            cv2.imshow("Camera",frame)
            if cv2.waitKey(1) & 0xff == ord('p'): break
        else: break
    cap.release()
    cv2.destroyAllWindows()