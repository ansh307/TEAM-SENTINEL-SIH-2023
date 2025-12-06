from mtcnn import MTCNN
import cv2

def detect_faces(image_path):
    img = cv2.imread(image_path)
    #origina  dimeenssions
    original_height, original_width = img.shape[:2]
    ##Callling MTCNN 
    detector = MTCNN()
    faces = detector.detect_faces(img)
    if faces:
        print("Person detected in the image.")
        for face in faces:
            x, y, width, height = face['box']
            scaling_factor_x = original_width / img.shape[1]
            scaling_factor_y = original_height / img.shape[0]

            x = int(x * scaling_factor_x)
            y = int(y * scaling_factor_y)
            width = int(width * scaling_factor_x)
            height = int(height * scaling_factor_y)
            ##createing FaceBox wheree the face is detectede 
            cv2.rectangle(img, (x, y), (x + width, y + height), (0, 255, 0), 2)
    else:
        print("No person detected in the image.")

    max_dimension = 800 
    if original_width > original_height:
        new_width = max_dimension
        new_height = int(original_height * (max_dimension / original_width))
    else:
        new_height = max_dimension
        new_width = int(original_width * (max_dimension / original_height))
    img = cv2.resize(img, (new_width, new_height))
    ##display Winfow for the resultsa
    cv2.imshow('Detected Faces', img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
#**************************************************
if __name__ == "__main__":
    # image_path ="D:/testPicturesSIH/38d01795007636d669b523e1e0c5f716.jpeg"
    # image_path ="D:/testPicturesSIH/peakpx.jpg"
    # image_path ="D:/testPicturesSIH/TestImage.jpg"
    image_path ="D:/testPicturesSIH/test123.jpg"
 
    detect_faces(image_path)


  # "D:/testPicturesSIH/peakpx.jpg"
    # "D:/testPicturesSIH/test123.jpg"
    # "D:/testPicturesSIH/TestImage.jpg"