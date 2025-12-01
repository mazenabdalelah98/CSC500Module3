# Part 2: Determine what time the alarm will go off

# Ask the user for the current hour
current_time = int(input("Enter the current time (0-23): "))

# Ask the user for how many hours to wait
hours_to_wait = int(input("Enter the number of hours to wait for the alarm: "))

# Calculate the alarm time using modulo 24
alarm_time = (current_time + hours_to_wait) % 24

# Display the result
print("The alarm will go off at", alarm_time, "on the 24-hour clock.")
