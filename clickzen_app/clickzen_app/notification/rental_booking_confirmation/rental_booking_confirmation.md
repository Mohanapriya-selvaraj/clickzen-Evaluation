<p>Dear {{ doc.customer }},</p>

<p>Your rental booking is confirmed.</p>
<p>From {{ doc.start_date }} to {{ doc.end_date }} ({{ doc.no_of_days }} days)<br>
Rental amount: {{ doc.total_rental_amount }}</p>

<p>Please show this QR code at our counter when you collect the equipment:</p>

<img src="https://api.qrserver.com/v1/create-qr-code/?size=200x200&data={{ doc.name }}" width="200" height="200">

<p>Thank you,<br>ClickZen</p>
