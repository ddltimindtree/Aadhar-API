from flask import Flask, render_template, request, session, redirect
import test_api as uidai
import generate_otp as go
import otp_logs as ol

app = Flask(__name__)

app.secret_key = 'D@ddy'

@app.route('/')
def index():
    return render_template('aadhaar_form.html')

@app.route('/getOTP', methods=['GET', 'POST'])
def getOTP():
    aadhaar_number = int(request.form['aadhaar_number'])
    
    if uidai.verifyAadharDetails(aadhaar_number):
        otp = go.generate_otp()

        ol.store_records(aadhaar_number, otp)
        
        return render_template('otp_verification_with_alert.html', aadhaar_number = aadhaar_number, invalid_otp="false")
        # return str(uidai.fetch_data(aadhaar_number)) 
    else:
        return "Invalid Aadhar Number or Detials Entered" 

@app.route('/verify_otp', methods = ['GET', 'POST'])
def verify_otp():
    otp = int(request.form['otp'])
    uid = request.form['aadhaar_number']

    if int(ol.fetch_record(int(uid))) == otp:
        ol.delete_record(int(uid))

        return render_template('successfull_verification.html') 
    else:
        return render_template('otp_verification_with_alert.html', aadhaar_number = uid, invalid_otp = "true")
    

if __name__ == '__main__':
    app.run(debug=True) 