import cv2
# image = cv2.imread(r"C:\Users\HP\OneDrive\Desktop\OpenCV\satyamMauryaimg.jpeg")
image = cv2.imread(r"satyamMauryaimg.jpeg")
if image is None:
    print("Error : Image not Found")
else:
    print("image loaded successfully")
    
    #  Show the image in a window
    
cv2.imshow("Image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
cv2.imwrite("satyamMauryaimg_copy.jpeg", image)

# Save the image to a new file
cv2.imwrite("satyamMauryaimg_copy.jpeg", image)



# image Dimensions

height, width, channels = image.shape
# print(f"Image Dimensions: Height={height}, Width={width}, Channels={channels}")




# gray scale image



gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
cv2.imshow("Gray Image", gray_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
