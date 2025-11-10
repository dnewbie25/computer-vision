import cv2

img = cv2.imread("1.jpeg")

img2=cv2.imread("1.jpeg", cv2.IMREAD_GRAYSCALE)

cv2.namedWindow("imagenNormal", cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty(
        "imagenNormal", 0,1 )
while True:

    #cv2.imshow("original", img)
   # cv2.imshow("escala de grises", img2)
    key = cv2.waitKey()
    if key == ord('g'):
        cv2.imshow("imagenNormal", img2)
        #cv2.imwrite("escalaDeGrises.png", img2)
    elif key == ord('n'):
        cv2.imshow("imagenNormal", img)
        #cv2.imwrite("imagenNormal.png", img)
    else:
        cv2.destroyAllWindows()
        break