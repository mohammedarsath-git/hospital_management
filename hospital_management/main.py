
import database


from patient import *

while True:

    print("\n" + "=" * 45)
    print("   HOSPITAL PATIENT MANAGEMENT SYSTEM")
    print("=" * 45)

    print("1. Add Patient")
    print("2. View All Patients")
    print("3. Search Patient")
    print("4. Update Patient")
    print("5. Delete Patient")
    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":
        add_patient()

    elif choice == "2":
        view_patients()

    elif choice == "3":
        search_patient()

    elif choice == "4":
        update_patient()

    elif choice == "5":
        delete_patient()

    elif choice == "6":
        print("\nThank you for using Hospital Management System!")
        break

    else:
        print("\nInvalid Choice! Please enter a number between 1 and 6.")
