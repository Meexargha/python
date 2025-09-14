# ----------------------
# Twilio connect with WhatsApp API
# datetime module - current and future datetime difference
# time module - time delay 
# 1. Twilio client setup 
# 2. User input - type of message
# 3. Scheduling logic - current time vs scheduled time
# 4. Send message 
# -------------------------

# Step 1: Libraries
from twilio.rest import Client 
from datetime import datetime
import time

# Step 2: Twilio credentials

client = Client(account_sid, auth_token)  # renamed to lowercase `client`

# Step 3: Define send message function
def send_whatsapp_message(recipient_number, message_body):
    try:
        message = client.messages.create(
            from_='whatsapp:+14155238886',
            body=message_body,
            to=f'whatsapp:{recipient_number}'
        )
        print(f'Message sent successfully! Message SID: {message.sid}')
    except Exception as e:
        print('An error occurred while sending the message:', e)

# -------------------------------
# Step 4: User input ( keep outside function)
name = input('Enter the recipient name: ')
recipient_number = input('Enter the recipient WhatsApp number with country code (e.g. +91...): ')
message_body = input(f'Enter the message you want to send to {name}: ')

# Step 5: Date and time for scheduling
date_str = input('Enter the date to send the message (YYYY-MM-DD): ')
time_str = input('Enter the time to send the message (HH:MM in 24-hour format): ')

# Step 6: Parse datetime and calculate delay
try:
    schedule_datetime = datetime.strptime(f'{date_str} {time_str}', "%Y-%m-%d %H:%M")
    current_datetime = datetime.now()
    time_difference = schedule_datetime - current_datetime
    delay_seconds = time_difference.total_seconds()

    if delay_seconds <= 0:
        print('The specified time is in the past. Please enter a future time.')
    else:
        print(f'Message scheduled to be sent to {name} at {schedule_datetime}.')

        # Step 7: Wait and send
        time.sleep(delay_seconds)
        send_whatsapp_message(recipient_number, message_body)

except ValueError:
    print("Invalid date or time format. Please follow the format YYYY-MM-DD and HH:MM.")
