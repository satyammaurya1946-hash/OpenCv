import cv2

img = cv2.imread("image.jpeg")

cv2.imshow("Image", img)

key = cv2.waitKey(5000)

print(key)

cv2.destroyAllWindows()