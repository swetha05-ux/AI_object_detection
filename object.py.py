import cv2
from ultralytics import YOLO
import pyttsx3

model = YOLO("yolov8n.pt")
engine = pyttsx3.init()

cap = cv2.VideoCapture(0)

last_object = ""

while True:
    ret, frame = cap.read()

    if ret:

        try:
            result = model(frame)

            object_name = "No Object Detected"
            highest_conf = 0

            for i in result:
                for box in i.boxes:
                    confidence = float(box.conf[0])
                    class_id = int(box.cls[0])
                    label = model.names[class_id]

                    if confidence > highest_conf:
                        highest_conf = confidence
                        object_name =label
                       

            text = f"Object: {object_name} ({highest_conf:.2%})"

            if object_name != "No objects detected" and object_name != last_object :
                engine.say(f"{object_name}dtected")
                engine.runAndWait()
                last_object = object_name

            cv2.putText(
                frame,
                text,
                (20,40),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0,255,0),
                2
            )
        except Exception as e:
            print("Error:",e)

        cv2.imshow("AI Object Analyzer", frame)

    # Press q to Quit
    key = cv2.waitKey(1)

    if key == ord('q'):
        break

# Release Camera
cap.release()
cv2.destroyAllWindows()
