import cv2 #import module cv2
import mediapipe as mp
capture = cv2.VideoCapture(0) #vidio capture pada devie kamera nomer 0
mp_hands = mp.solutions.hands # inisialisasi deteksi tangan
hand = mp_hands.Hands() #variable tangan untuk menyimpan konfigurasi deteksi tangan

while True:
    success, img = capture.read() #menyimpan citrs tangkapan kamera ke img
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB) #merubah warna img ke RGB
    results = hand.process(imgRGB) #melakukan pemrosesan dari citra imgRGB
    if results.multi_hand_landmarks:
        print("tangan") #ketika tangan terdeteksi menampilkan "tangan" pada terminal
    else:
        print("tidak ada") #ketika tangan terdeteksi menampilkan "tidak ada" pada terminal
    cv2.imshow("webcam", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
capture.release() #tutup webcam dan jendela tampilan saat q ditekan
cv2.destroyAllWindows()