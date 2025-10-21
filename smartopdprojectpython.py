import datetime
import csv

# Doctor schedule (dictionary)
doctor_schedule = {
    "Monday": ["Dr Mukesh", "Dr Vicky", "Dr Aman"],
    "Tuesday": ["Dr Mehta", "Dr Rohan", "Dr Rima"],
    "Wednesday": ["Dr Sonali", "Dr Deepak"],
    "Thursday": ["Dr Jethalal", "Dr Tarak Mehta"],
    "Friday": ["Dr Daya", "Dr Madhavi"],
    "Saturday": ["Dr Popatlal", "Dr Iyer"],
    "Sunday": ["Dr Rima", "Dr Mukesh"]
}

# Function to display doctors
def show_doctors(day):
    print(f"\n📅 Today is {day}")
    print("✅ Available Doctors:")
    for doc in doctor_schedule.get(day, []):
        print(f"  - {doc}")

# Function to register patient
def register_patient():
    print("\n🩺 Welcome to Smart OPD Registration System")
    name = input("Enter Patient Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender (M/F): ")
    reason = input("Enter Reason for Visit: ")

    today = datetime.datetime.now().strftime("%A")
    show_doctors(today)

    doctor_choice = input("Select Doctor from above list: ").strip()

    if doctor_choice in doctor_schedule[today]:
        print(f"✅ Doctor {doctor_choice} assigned to {name}")
        with open("patient_records.csv", "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, age,  gender,  reason,  doctor_choice,  today])
        print("📝 Registration Saved!\n")
    else:
        print("❌ Invalid Doctor. Please select from today's available list.\n")

# Main menu
def main():
    while True:
        print("\n📌 Main Menu:")
        print("1. Register Patient")
        print("2. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            register_patient()
        elif choice == "2":
            print("👋 Thank you for using Smart OPD.")
            break
        else:
            print("❌ Invalid Choice. Try again.")

# Start
main()