import cv2

img = cv2.imread("1.jpeg", cv2.IMREAD_GRAYSCALE)
cv2.imshow("escala de grises", img)

cv2.waitKey()
cv2.destroyAllWindows()
