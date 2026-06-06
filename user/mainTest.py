import cv2
from keras.models import load_model
from PIL import Image
import numpy as np

#loading an image
model=load_model('BrainTumor10Epochs.h5')

image=cv2.imread('pred\pred5.jpg')

#image resizing
img=Image.fromarray(image)

img=img.resize((64,64))
#conveting back to numpy array
img=np.array(img)
#expanding dimensions
input_img=np.expand_dims(img, axis=0)
#model prediction
result=model.predict(input_img)
#result_final=np.argmax(result,axis=-1)
print(result)
