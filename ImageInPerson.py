import cv2

# Load the pre-trained Haar Cascade classifier for face detection
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

# Function to detect faces in an image and check if a person is present
def detect_faces(image_path):
    # Load the image
    img = cv2.imread(image_path)
    
    # Get the original dimensions of the image
    original_height, original_width = img.shape[:2]

    # Calculate the resizing factor based on the original dimensions
    # Here, we'll set a maximum width or height to control the size of the displayed image
    max_dimension = 800  # Adjust this value as needed
    if original_width > original_height:
        scaling_factor = max_dimension / original_width
    else:
        scaling_factor = max_dimension / original_height

    # Resize the image based on the calculated scaling factor
    img = cv2.resize(img, None, fx=scaling_factor, fy=scaling_factor)

    # Convert the image to grayscale for face detection
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect faces in the grayscale image
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # Check if any faces are detected
    if len(faces) > 0:
        print("Person detected in the image.")
        # Draw rectangles around the detected faces
        for (x, y, w, h) in faces:
            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
    else:
        print("No person detected in the image.")

    # Display the resized image with detected faces
    cv2.imshow('Detected Faces', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()




# Example usage
if __name__ == "__main__":
    image_path ="D:\Mobile Pictures\Camera\IMG_20220225_150757.jpg"
    detect_faces(image_path)


