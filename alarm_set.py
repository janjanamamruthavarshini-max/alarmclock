def set_alarm():
    print("--- Welcome to the Python Alarm Clock ---")
    
    # 1. Get user input for the alarm time
    while True:
        alarm_time = input("Set your alarm time (Format: HH:MM:SS, 24-hour clock): ").strip()
        try:
            # Validate input format
            time.strptime(alarm_time, "%H:%M:%S")
            break
        except ValueError:
            print("Invalid time format! Please use HH:MM:SS (e.g., 07:30:00).")

    print(output := f"\nAlarm successfully set for {alarm_time}. Keep this script running...")
    
    # 2. Loop for continuous time checking
    while True:
        # Get the current system time in HH:MM:SS format
        current_time = datetime.now().strftime("%H:%M:%S")
        
        # Check if current time matches the alarm time
        if current_time == alarm_time:
            print("\n[WAKE UP!] Time to get to work!")
            
            # 3. Audio alert loop (Beeps 5 times)
            for _ in range(5):
                # winsound.Beep(frequency_in_Hz, duration_in_milliseconds)
                winsound.Beep(1000, 1000) 
                time.sleep(0.5) 
            break
            
        # Wait 1 second before checking the time again to reduce CPU usage
        time.sleep(1)

if _name_ == "_main_":
    set_alarm()