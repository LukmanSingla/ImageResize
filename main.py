import os 
import cv2

inputI="Images"
output="Resized"
scalingFactor=float(input("Enter scaling factor (e.g., 0.5, 1, 2): ").strip())  
if scalingFactor<1:
    for filename in os.listdir(inputI):

        imgpath=os.path.join(inputI,filename)
        img=cv2.imread(imgpath)

        if img is None:
            print("Skipping",filename)
            continue

        height=int(img.shape[0]*scalingFactor)
        width=int(img.shape[1]*scalingFactor)
        finalImg=cv2.resize(img,(width,height))

        cv2.imwrite(os.path.join(output,filename),finalImg)
        print("Resized : ",filename)
else: 
    print("Enter Correct Scaling Factor")