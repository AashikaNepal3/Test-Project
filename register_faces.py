import cv2
import os


def register_faces(name: str) -> None:
    """
    Register 3 face images (front, left, right) of a person using webcam input.
    """
    # Load Haar cascade for face detection
    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    )

    # Create folder to save images
    save_dir = os.path.join("face_registered", name)
    os.makedirs(save_dir, exist_ok=True)

    # Open webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Cannot open webcam")
        return

    capture_order = ["front", "left", "right"]
    current_step = 0

    print(f"[INFO] Registering face for: {name}")
    print("Press 's' to save the face for the current angle. Press 'q' to quit.")

    while current_step < len(capture_order):
        ret, frame = cap.read()
        if not ret:
            continue

        # Convert to grayscale for detection
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        # Detect faces
        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=7,
            minSize=(60, 60),
            flags=cv2.CASCADE_SCALE_IMAGE
        )

        display_frame = frame.copy()

        # Draw rectangles on detected faces
        for (x, y, w, h) in faces:
            cv2.rectangle(display_frame, (x, y), (x + w, y + h), (255, 55, 67), 2)

        # Instruction text
        angle = capture_order[current_step]
        cv2.putText(
            display_frame,
            f"Capture: {angle.upper()} | Press 's' to save, 'q' to quit",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0),
            2
        )

        # Show the frame
        cv2.imshow('Register Face', display_frame)

        key = cv2.waitKey(1) & 0xFF

        if key == ord('q'):
            # Quit early
            break
        elif key == ord('s') and len(faces) > 0:
            # Save first detected face
            (x, y, w, h) = faces[0]
            face_crop = frame[y:y + h, x:x + w]
            file_path = os.path.join(save_dir, f"{angle}.jpg")
            cv2.imwrite(file_path, face_crop)
            print(f"[INFO] Saved {angle} face to {file_path}")
            current_step += 1

    cap.release()
    cv2.destroyAllWindows()

    if current_step == 3:
        print("[DONE] Face registration complete.")
    else:
        print("[INFO] Process exited early.")


if __name__ == "__main__":
    register_faces("Your_Name_Here")
