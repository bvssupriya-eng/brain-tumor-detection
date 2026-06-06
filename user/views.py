from django.shortcuts import render,redirect
from django.contrib import messages
from . models import *
from django.views import View

import os
import tensorflow as tf
import numpy as np
from keras.preprocessing import image
from PIL import Image
import cv2
from keras.models import load_model
from werkzeug.utils import secure_filename



# Create your views here.
def index(request):
    return render(request, 'index.html',{'title': 'Home'})

def signup(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        email=request.POST['email']
        #stored_data in db is old_data and then checked if name and email is matched
        old_data=Register.objects.filter(username=username,email=email).first() 
        #if old_data is matched then error 
        if old_data is not None:  
            messages.add_message(request,messages.ERROR,'You have already been logged in! Enter correct credentials!')
            return redirect('signup')
        else:
            data=Register.objects.create(username=username,password=password,email=email)
            messages.add_message(request,messages.SUCCESS,'Successfully Registered!!')
            return redirect('login')
    else:
        return render(request, 'signup.html',{'title': 'Signin'})

def login(request):
    if request.method=='POST':
        password=request.POST['password']
        email=request.POST['email']
        data=Register.objects.filter(password=password,email=email).first()
        if data is not None:
            request.session['email']=email
            messages.add_message(request,messages.SUCCESS,'Successfully Login!!')
            return redirect('detection')
        else:
            messages.add_message(request,messages.SUCCESS,'Please enter correct credentials!')
            return redirect('login')
    else:
        return render(request, 'login.html',{'title': 'login'})


def detection(request):
    return render(request, 'detection.html')
    


model =load_model('BrainTumor10Epochs.h5')

def get_className(classNo):
	if classNo==0:
		return "Brain Tumor not detected"
	elif classNo==1:
		return "Brain Tumor detected. Symptoms: Severe headaches, nausea or vomiting, double vision or loss of vision, dizziness or loss of balance, sudden inability to speak, weakness or numbness that gradually worsens on one side of the body"


def getResult(img):
    image=cv2.imread(img)
    image = Image.fromarray(image, 'RGB')
    image = image.resize((64, 64))
    image=np.array(image)
    input_img = np.expand_dims(image, axis=0)
    result=model.predict(input_img)
    return result


def upload(request):
    if request.method == 'POST':
        file = request.FILES['file']
        file_path = os.path.join('uploads', file.name)
        with open(file_path, 'wb+') as f:
            for chunk in file.chunks():
                f.write(chunk)
        value = getResult(file_path)
        result = get_className(value)
        context={ 'result':result}
        return render(request, 'detection.html',  context)
    else:
        return render(request, 'import.html')


