import cv2

image = cv2.imread('rocket.jpg')
cv2.imshow('Photo', image)
cv2.waitKey(0)
cv2.destroyAllWindows()

video = cv2.VideoCapture(0)
while True:
    ret, frame = video.read()
    cv2.imshow("Camera", frame)
    if cv2.waitKey(1) & 0xFF == ord(' '):
        break
video.release()
cv2.destroyAllWindows()