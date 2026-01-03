import cv2

from detector import ObjectDetector
from distance import estimate_distance, distance_bucket
from direction import get_direction
from language import get_label, build_sentence
from audio import announce

LANGUAGE = "en"          # change to "hi" for Hindi
MAX_DISTANCE_CM = 400
CONFIDENCE = 0.65
IMPORTANT_CLASSES = {"person", "chair", "car"}   # Navigation-relevant classes (can be extended easily)

# def main():
#     cap = cv2.VideoCapture(0)
#     detector = ObjectDetector(confidence=CONFIDENCE)

#     print("🚀 Drishti started. Press 'q' to exit.")

#     while True:
#         ret, frame = cap.read()
#         if not ret:
#             break

#         h, w = frame.shape[:2]
#         detections = detector.detect(frame)

#         for det in detections:
#             x1, y1, x2, y2 = det["bbox"]
#             label = det["label"]

#             pixel_width = x2 - x1
#             distance = estimate_distance(pixel_width, label)
#             direction = get_direction(x1, x2, w)

#             # Draw bounding box
#             cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

#             draw_text = f"{label} {distance}cm" if distance else label
#             cv2.putText(
#                 frame,
#                 draw_text,
#                 (x1, y1 - 10),
#                 cv2.FONT_HERSHEY_SIMPLEX,
#                 0.7,
#                 (255, 0, 0),
#                 2
#             )

#             if distance and distance < MAX_DISTANCE_CM:
#                 spoken_label = get_label(label, LANGUAGE)
#                 sentence = build_sentence(spoken_label, direction, LANGUAGE)
#                 announce(sentence, LANGUAGE)

#         cv2.imshow("Drishti", frame)

#         if cv2.waitKey(1) & 0xFF == ord("q"):
#             break

#     cap.release()
#     cv2.destroyAllWindows()



def main():
    cap = cv2.VideoCapture(0)
    detector = ObjectDetector(confidence=CONFIDENCE)

    print("🚀 Drishti running — press 'q' to exit")

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            h, w = frame.shape[:2]
            detections = detector.detect(frame)

            for det in detections:
                label = det["label"]

                # OBJECT FILTERING
                if label not in IMPORTANT_CLASSES:
                    continue

                x1, y1, x2, y2 = det["bbox"]

                pixel_width = x2 - x1
                distance_cm = estimate_distance(pixel_width, label)
                bucket = distance_bucket(distance_cm)
                direction = get_direction(x1, x2, w)

                # DRAW BOX
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                draw_text = f"{label} ({bucket})" if bucket else label
                cv2.putText(
                    frame,
                    draw_text,
                    (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 0, 0),
                    2
                )

                # ANNOUNCEMENT LOGIC
                if distance_cm and distance_cm < MAX_DISTANCE_CM and bucket:
                    spoken_label = get_label(label, LANGUAGE)
                    sentence = build_sentence(
                        spoken_label,
                        direction,
                        bucket,
                        LANGUAGE
                    )
                    announce(sentence, LANGUAGE)

            cv2.imshow("Drishti", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()

