import qrcode 

#Taking UPI ID as input from the user 
upi_id =input(("Enter your UPI ID = "))

#URL Format 
#UPI://pay?pa=UPI_ID&apn=NAME&am=AMOUNT&cu=CURRENCY&tn=MESSAGE

#Defining the payment URL based on the UPI ID and Payment App 
#You can modify these URLs based on your payment apps you want to support
phonepay_url=f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
paytm_url=f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"
google_pay_url=f"upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234"

#Create QR Code for each payment app
phonepe_qr=qrcode.make(phonepay_url)
paytm_qr=qrcode.make(paytm_url)
google_pay_qr=qrcode.make(google_pay_url)

#Save the Qr code to image file(Optional Step)
phonepe_qr.save('phonepe_qr.png')
paytm_qr.save('paytm_qr.png')
google_pay_qr.save('google_pay_qr.png')

#Display QR Codes (for that you may need to isntall pil/pillow library)
phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show()