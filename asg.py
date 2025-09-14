import pywhatkit
import time


recipients = [ '+917864845794']

# Message to send
message = input("Enter the message to send to everyone: ")

# Loop through all recipients
for number in recipients:
    current_time = time.localtime()
    hour = current_time.tm_hour
    minute = current_time.tm_min + 1  # send in the next minute

    print(f"Scheduling message to {number} at {hour}:{minute}")
    pywhatkit.sendwhatmsg(number, message, hour, minute, wait_time=10)

    
