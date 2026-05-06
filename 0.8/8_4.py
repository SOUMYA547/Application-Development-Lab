appointments = {}

def schedule_appointment():
    pid = input("Enter Patient ID: ")
    
    if pid in appointments:
        print("Appointment already exists for this Patient ID.")
        return
    
    name = input("Enter Patient Name: ")
    doctor = input("Enter Doctor Name: ")
    department = input("Enter Department: ")
    date = input("Enter Date (DD-MM-YYYY): ")
    time = input("Enter Time Slot: ")

    appointments[pid] = {
        "Name": name,
        "Doctor": doctor,
        "Department": department,
        "Date": date,
        "Time": time
    }

    print("\nAppointment Scheduled Successfully!")
    print(f"Patient: {name} ({pid})")
    print(f"Doctor: {doctor}")
    print(f"Department: {department}")
    print(f"Date: {date}")
    print(f"Time: {time}")

def cancel_appointment():
    pid = input("Enter Patient ID to cancel: ")
    
    if pid in appointments:
        del appointments[pid]
        print("Appointment Cancelled Successfully.")
    else:
        print("No appointment found for this Patient ID.")

def reschedule_appointment():
    pid = input("Enter Patient ID to reschedule: ")
    
    if pid in appointments:
        date = input("Enter New Date (DD-MM-YYYY): ")
        time = input("Enter New Time Slot: ")
        
        appointments[pid]["Date"] = date
        appointments[pid]["Time"] = time
        
        print("Appointment Rescheduled Successfully.")
    else:
        print("No appointment found.")

def view_doctor_schedule():
    doctor = input("Enter Doctor Name: ")
    found = False
    
    print(f"\nAppointments for {doctor}:")
    for pid, details in appointments.items():
        if details["Doctor"] == doctor:
            print(f"Patient ID: {pid}, Name: {details['Name']}, Date: {details['Date']}, Time: {details['Time']}")
            found = True
    
    if not found:
        print("No appointments found for this doctor.")

# Menu-driven system
while True:
    print("\n--- Hospital Appointment System ---")
    print("1. Schedule Appointment")
    print("2. Cancel Appointment")
    print("3. Reschedule Appointment")
    print("4. View Doctor Schedule")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        schedule_appointment()
    elif choice == "2":
        cancel_appointment()
    elif choice == "3":
        reschedule_appointment()
    elif choice == "4":
        view_doctor_schedule()
    elif choice == "5":
        print("Exiting system. Thank you!")
        break
    else:
        print("Invalid choice. Please try again.")
