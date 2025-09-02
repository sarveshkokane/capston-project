from werkzeug.utils import secure_filename
from flask import Flask, render_template, request
from keras.models import load_model
import cv2
import os
import numpy as np
import pickle
import os

os.environ['TF_ENABLE_ONEDNN_OPTS'] = '0'

app = Flask(__name__)

# Model prefetch
modelpath1 = './64x3-CNN.model'
modelpath2 = './MobileNet-DR.model'
model1 = load_model(modelpath1)
model2 = load_model(modelpath2)



def predict_label(img_path):
    img = cv2.imread(img_path)
    RGBImg = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    RGBImg = cv2.resize(RGBImg, (224, 224))
    image = np.array(RGBImg) / 255.0
    pred = model1.predict(np.array([image]))

    pred = np.argmax(pred,axis=1)
    print(pred)
    prediction = ''
    if pred[0] == 1:
        prediction = 'No diabetic Retina'

        return f"The prediction is  {prediction}!"
    else :
        pred_2 = model2.predict(np.array([image]))
        pred_2 = np.argmax(pred_2, axis=1)[0]
        print(pred_2)
        if pred_2 == 0:
            prediction = 'Mild Diabetic Retina'
            remedy = 'Treatments for mild diabetic retinopathy include eye exams, injections, and laser treatments.'
        elif pred_2 == 1:
            prediction = 'Moderate Diabetic Retina'
            remedy = 'Anti-VEGF drugs or corticosteroids can be injected into the eye to slow or reverse the disease.'
        elif pred_2 == 2:
            prediction = 'Proliferated Diabetic Retina'
            remedy = 'laser treatment, eye injections, steroid eye implants, or eye surgery.'
        elif pred_2 == 3:
            prediction = 'Severe Diabetic Retina'
            remedy = 'Eye surgery Involves removing blood or scar tissue from the eye'
        return f"The prediction is {prediction}"
        #return prediction, remedy
        
def predict_remedy(img_path):
    img = cv2.imread(img_path)
    RGBImg = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    RGBImg = cv2.resize(RGBImg, (224, 224))
    image = np.array(RGBImg) / 255.0
    pred = model1.predict(np.array([image]))

    pred = np.argmax(pred,axis=1)
    print(pred)
    prediction = ''
    if pred[0] == 1:
        prediction = 'No diabetic Retina'

        return f"The prediction is  {prediction}!"
    else :
        pred_2 = model2.predict(np.array([image]))
        pred_2 = np.argmax(pred_2, axis=1)[0]
        print(pred_2)
        if pred_2 == 0:
            prediction = 'Mild Diabetic Retina'
            remedy = 'Treatments for mild diabetic retinopathy include eye exams, injections, and laser treatments.'
        elif pred_2 == 1:
            prediction = 'Moderate Diabetic Retina'
            remedy = 'Anti-VEGF drugs or corticosteroids can be injected into the eye to slow or reverse the disease.'
        elif pred_2 == 2:
            prediction = 'Proliferated Diabetic Retina'
            remedy = 'laser treatment, eye injections, steroid eye implants, or eye surgery.'
        elif pred_2 == 3:
            prediction = 'Severe Diabetic Retina'
            remedy = 'Eye surgery Involves removing blood or scar tissue from the eye'
        #return f"The prediction is  {prediction} and \n Remedy is {remedy} !"
        return remedy


# routes
@app.route("/", methods=['GET', 'POST'])
def main():
    if request.method == 'POST':
        if 'username' in request.form and 'password' in request.form:
            username = request.form['username']
            password = request.form['password']
            if username == 'admin' and password == 'password':
                msg = 'you have successfully logged-in'
                return render_template('index.html',msg=msg)
            else:
                msg = 'Please enter correct credentials !'
                return render_template('sign-in.html', msg =msg)
    return render_template('sign-in.html', msg="")


@app.route("/submit", methods=['GET', 'POST'])
def get_output():
    if request.method == 'POST':
        img = request.files['my_image']  # 1. Get uploaded image from the form
        if img and img.filename != '':   # 2. Check that a file was uploaded
            filename = secure_filename(img.filename)  # 3. Make filename safe
            img_path = os.path.join('static', filename)  # 4. Set path to save it

            img.save(img_path)  # 5. ✅ Save the image to the static folder

            prediction = predict_label(img_path)  # 6. Read and process the image
            remedy = predict_remedy(img_path)

            # 7. Send result to HTML template
            return render_template("index.html", prediction=prediction, remedy=remedy, img_path=img_path)
        else:
            # 8. Handle case where no image is uploaded
            return render_template("index.html", prediction="Please upload a valid image.")




if __name__ == '__main__':
    # app.debug = True
    #app.run(debug=True)
    HOST = os.environ.get('SERVER_HOST', 'localhost')
    try:
        PORT = int(os.environ.get('SERVER_PORT', '5555'))
    except ValueError:
        PORT = 5555
    app.run(HOST, PORT)
