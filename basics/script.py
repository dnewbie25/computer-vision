import cv2

img = cv2.imread("1.jpeg")

cv2.imshow("original", img)

cv2.waitKey() #cualquier tecla para cerrar
cv2.destroyAllWindows() #destruir ventanas
cv2.imwrite("imagenguardada.jpeg", img) # guardar