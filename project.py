import qrcode

# Taking UPI ID as input from the user
upi_id = input("Enter the UPI ID: ")

# Creating the UPI payment URLs (you can modify the name and amount as per your requirement)
phone_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&am=123&cu=INR'
paytm_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&am=123&cu=INR'
google_pay_url = f'upi://pay?pa={upi_id}&pn=Recipient%20Name&am=123&cu=INR'

# Creating QR codes for the UPI payment URLs
phonepe_qr = qrcode.make(phone_url)
paytm_qr = qrcode.make(paytm_url)
google_pay_qr = qrcode.make(google_pay_url)

# Saving the QR codes as image files
phonepe_qr.save('phonepe_upi_qr.png')
paytm_qr.save('paytm_upi_qr.png')
google_pay_qr.save('google_pay_upi_qr.png')

# Displaying the QR codes (you may need to install the Pillow library)
phonepe_qr.show()
paytm_qr.show()
google_pay_qr.show()
