import qrcode

#Taking UPI ID as a input
upi_id=input("Enter yourUPI ID =")

#upi://pay?pa=UPI_ID&pn=NAME&am=Amount&cu=CURRENCY&tn=MESSAGE

#Defining the payment URL based on the UPI ID and the payment app
#You can modify these URLs based on the payment apps you want to support

phonepe_url= f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
paytm1_url=f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'
google_pay_url= f'upi://pay?pa={upi_id}&pn=Recipient%20Name&mc=1234'

#Create QR codes for each payment app
phonepe_qr = qrcode.make(phonepe_url)
paytm1_qr = qrcode.make(paytm1_url)
google_pay_qr = qrcode.make(google_pay_url)

#save the QR Code
#phonepe_qr.show()

#Display the QR Code
phonepe_qr.show()
paytm1_qr.show()
google_pay_qr.show()