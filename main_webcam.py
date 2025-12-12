import os
import cv2
from pyzbar.pyzbar import decode
import matplotlib.pyplot as plt
import numpy as np
import datetime
import time
authorized_users = []
with open('./whitelist.txt','r') as f:
   authorized_users = [l.strip() for l in f.readlines() if len(l.strip()) > 0]
logpath='./log.txt'
cap = cv2.VideoCapture(0,cv2.CAP_DSHOW)
most_recent_access={}
time_between_logs_th = 5

while True:
 
 ret, frame = cap.read()
 
 cv2.imshow('webcam', frame)
 qr_info = decode(frame)

 if len(qr_info) > 0:
   qr = qr_info[0]
   data = qr.data
   rect =qr.rect
   polygon= qr.polygon
   print(data, type(data))
   if data.decode() in authorized_users:
    cv2.putText(frame, "ACCESSGRANTED", (rect.left, rect.top),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
    last_time = most_recent_access.get(data, 0)
    if time.time() - last_time > time_between_logs_th:
     with open(logpath,'a') as f:
       f.write('{},{}\n'.format(data.decode(),datetime.datetime.now()))
       most_recent_access[data] = time.time()
    else:
     cv2.putText(frame, "ACCESSDENIED", (rect.left, rect.top),cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)
   frame = cv2.rectangle(frame, (rect.left, rect.top) ,(rect.left + rect.width,rect.top+rect.height),(0,255,0),5)
   frame = cv2.polylines(frame, [np.array(polygon)], True, (255,0,0),5)
   cv2.imshow('webcam',frame)
 if cv2.waitKey(1) & 0xFF == ord('q'):
   break

cap.release()
cv2.destroyAllWindows()
