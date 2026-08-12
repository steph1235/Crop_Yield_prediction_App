

# Create your views here.
from django.shortcuts import render
from .forms import CropForm
import numpy as np
import joblib
import os
from django.conf import settings


# load ML model
model_path = os.path.join(settings.BASE_DIR,'crop_yield_prediction_model.pkl')
model = joblib.load(open(model_path, 'rb'))


def predict_crop(request):

    result = None

    if request.method == 'POST':

        form = CropForm(request.POST)

        if form.is_valid():

            nitrogen = form.cleaned_data['nitrogen']
            phosphorus = form.cleaned_data['phosphorus']
            potassium = form.cleaned_data['potassium']
            temperature = form.cleaned_data['temperature']
            humidity = form.cleaned_data['humidity']
            ph = form.cleaned_data['ph']

            features = np.array([[

                nitrogen,
                phosphorus,
                potassium,
                temperature,
                humidity,
                ph

            ]])

            prediction = model.predict(features)

            result = round(prediction[0],2)

    else:
        form = CropForm()
        result=None

    return render(request,'predict.html',{
        'form':form,
        'result':result
    })
