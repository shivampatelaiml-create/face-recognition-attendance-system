import cv2
import numpy as np
import face_recognition
import os
from datetime import datetime

# ============================================================
# FACE RECOGNITION ATTENDANCE SYSTEM
# ------------------------------------------------------------
# Description : Marks attendance automatically using webcam
#               by recognizing registered faces in real-time.
# Libraries   : OpenCV, face_recognition, NumPy
# Author      : Shivam
# ============================================================


# ============================================================
# STEP 1: CREATE ATTENDANCE CSV FILE (if it doesn't exist)
# ============================================================
CSV_FILE = 'Attendance.csv'

if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w') as f:
        f.write('Name,Date,Time')
    print(f"[INFO] '{CSV_FILE}' created.")


# ============================================================
# STEP 2: LOAD REGISTERED FACE IMAGES FROM 'Images/' FOLDER
# ============================================================
IMAGES_PATH = 'Images'
images = []   # List to store loaded images
names = []    # List to store corresponding names (from filenames)

print("[INFO] Loading images from 'Images/' folder...")

for file in os.listdir(IMAGES_PATH):
    img = cv2.imread(f'{IMAGES_PATH}/{file}')

    if img is None:
        print(f"[WARNING] Could not load image: {file} — skipping.")
        continue

    images.append(img)
    names.append(os.path.splitext(file)[0])  # Use filename (without extension) as name

print(f"[INFO] Images loaded: {names}")


# ============================================================
# STEP 3: ENCODE ALL LOADED FACE IMAGES
# ============================================================
def encode_faces(image_list):
    """
    Converts a list of face images into 128-dimensional face encodings.

    Parameters:
        image_list (list): List of BGR images (from OpenCV).

    Returns:
        list: List of face encodings (numpy arrays).
    """
    encodings = []

    for img in image_list:
        # Convert BGR (OpenCV format) to RGB (face_recognition format)
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        enc = face_recognition.face_encodings(img_rgb)

        if len(enc) > 0:
            encodings.append(enc[0])
        else:
            print("[WARNING] No face detected in one of the images. Please use a clear, front-facing photo.")

    return encodings


print("[INFO] Encoding faces, please wait...")
encode_list = encode_faces(images)
print(f"[INFO] Encoding complete. {len(encode_list)} face(s) encoded successfully.")


# ============================================================
# STEP 4: MARK ATTENDANCE IN CSV (with duplicate prevention)
# ============================================================
def mark_attendance(name):
    """
    Writes the person's name, date, and time to Attendance.csv.
    Prevents duplicate entries for the same person on the same day.

    Parameters:
        name (str): The recognized person's name.
    """
    with open(CSV_FILE, 'a+') as f:
        f.seek(0)
        existing_data = f.readlines()
        recorded_entries = []

        today = datetime.now().strftime('%d-%m-%Y')

        # Build a list of (Name, Date) pairs already in the file
        for line in existing_data:
            entry = line.strip().split(',')
            if len(entry) >= 2:
                recorded_entries.append((entry[0], entry[1]))

        # Only mark attendance if this person hasn't been recorded today
        if (name, today) not in recorded_entries:
            now = datetime.now()
            date_string = now.strftime('%d-%m-%Y')
            time_string = now.strftime('%H:%M:%S')

            f.write(f'\n{name},{date_string},{time_string}')
            print(f"[ATTENDANCE] Marked: {name} | Date: {date_string} | Time: {time_string}")
        else:
            print(f"[INFO] Attendance already marked for {name} today.")


# ============================================================
# STEP 5: START WEBCAM AND RUN REAL-TIME FACE RECOGNITION
# ============================================================
print("[INFO] Starting webcam... Press 'ESC' to quit.")

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()

    if not success:
        print("[ERROR] Unable to access webcam. Please check your camera connection.")
        break

    # Resize frame to 1/4 size for faster processing
    img_small = cv2.resize(img, (0, 0), None, 0.25, 0.25)
    img_small_rgb = cv2.cvtColor(img_small, cv2.COLOR_BGR2RGB)

    # Detect face locations and compute encodings in current frame
    face_locations = face_recognition.face_locations(img_small_rgb)
    face_encodings = face_recognition.face_encodings(img_small_rgb, face_locations)

    for face_encoding, face_location in zip(face_encodings, face_locations):
        # Compare detected face with all known faces
        matches = face_recognition.compare_faces(encode_list, face_encoding)
        face_distances = face_recognition.face_distance(encode_list, face_encoding)

        # Find the best match (smallest distance)
        best_match_index = np.argmin(face_distances)

        if matches[best_match_index]:
            name = names[best_match_index].upper()

            # Scale face location back to original frame size (x4)
            top, right, bottom, left = face_location
            top, right, bottom, left = top * 4, right * 4, bottom * 4, left * 4

            # Draw a green rectangle around the detected face
            cv2.rectangle(img, (left, top), (right, bottom), (0, 255, 0), 2)

            # Display the person's name above the rectangle
            cv2.putText(img, name, (left, top - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            # Mark attendance in the CSV file
            mark_attendance(name)

    # Show the live webcam feed with face annotations
    cv2.imshow('Face Recognition Attendance System', img)

    # Press 'ESC' key to exit the program
    if cv2.waitKey(1) & 0xFF == 27:
        print("[INFO] Exiting program.")
        break

# Release webcam and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()
