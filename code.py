import cv2
import numpy as np

def apply_filter(image, filter_type):
    filtered = image.copy()
    if filter_type == "red":
        filtered[:, :, 0] = 0   
        filtered[:, :, 1] = 0  

    elif filter_type == "green":
        filtered[:, :, 0] = 0   
        filtered[:, :, 2] = 0   

    elif filter_type == "blue":
        filtered[:, :, 1] = 0   
        filtered[:, :, 2] = 0   

    elif filter_type == "yellow":
        filtered[:, :, 0] = 0   

    elif filter_type == "purple":
        filtered[:, :, 1] = 0   

    elif filter_type == "cyan":
        filtered[:, :, 2] = 0   

    elif filter_type == "gray":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        filtered = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    elif filter_type == "blur":
        filtered = cv2.GaussianBlur(image, (15, 15), 0)

    elif filter_type == "canny":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        edges = cv2.Canny(gray, 100, 200)
        filtered = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)

    return filtered

image_path = "img.png"  
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")

else:
    filter_type = "original"

    print("Press keys for filters:")
    print("r = Red")
    print("g = Green")
    print("b = Blue")
    print("y = Yellow")
    print("p = Purple")
    print("c = Cyan")
    print("h = Gray")
    print("l = Blur")
    print("e = Canny Edge")
    print("q = Quit")

    while True:

        if filter_type == "original":
            filtered_image = image.copy()
        else:
            filtered_image = apply_filter(image, filter_type)

        cv2.imshow("Color Filters", filtered_image)

        key = cv2.waitKey(0) & 0xFF

        if key == ord('r'):
            filter_type = "red"

        elif key == ord('g'):
            filter_type = "green"

        elif key == ord('b'):
            filter_type = "blue"

        elif key == ord('y'):
            filter_type = "yellow"

        elif key == ord('p'):
            filter_type = "purple"

        elif key == ord('c'):
            filter_type = "cyan"

        elif key == ord('h'):
            filter_type = "gray"

        elif key == ord('l'):
            filter_type = "blur"

        elif key == ord('e'):
            filter_type = "canny"


        elif key == ord('q'):
            print("Exiting...")
            break

        else:
            print("Invalid key!")

    cv2.destroyAllWindows()