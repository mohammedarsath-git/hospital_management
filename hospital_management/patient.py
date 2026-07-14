import sqlite3

# -----------------------------
# Add Patient
# -----------------------------
def add_patient():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    patient_id = int(input("Enter Patient ID: "))
    name = input("Enter Name: ")
    age = int(input("Enter Age: "))
    gender = input("Enter Gender: ")
    phone = input("Enter Phone Number: ")
    address = input("Enter Address: ")
    disease = input("Enter Disease: ")

    cursor.execute("""
    INSERT INTO patient
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (patient_id, name, age, gender, phone, address, disease))

    conn.commit()
    conn.close()

    print("\nPatient Added Successfully!\n")


# -----------------------------
# View All Patients
# -----------------------------
def view_patients():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM patient")
    records = cursor.fetchall()

    print("\n------ Patient List ------")

    if len(records) == 0:
        print("No records found.")
    else:
        for row in records:
            print(row)

    conn.close()


# -----------------------------
# Search Patient
# -----------------------------
def search_patient():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    pid = int(input("Enter Patient ID: "))

    cursor.execute("SELECT * FROM patient WHERE patient_id=?", (pid,))
    record = cursor.fetchone()

    if record:
        print("\nPatient Found")
        print(record)
    else:
        print("\nPatient Not Found")

    conn.close()


# -----------------------------
# Update Patient
# -----------------------------
def update_patient():
    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    pid = int(input("Enter Patient ID to Update: "))

    cursor.execute("SELECT * FROM patient WHERE patient_id=?", (pid,))
    record = cursor.fetchone()

    if record:

        name = input("Enter New Name: ")
        age = int(input("Enter New Age: "))
        gender = input("Enter New Gender: ")
        phone = input("Enter New Phone: ")
        address = input("Enter New Address: ")
        disease = input("Enter New Disease: ")

        cursor.execute("""
        UPDATE patient
        SET
        name=?,
        age=?,
        gender=?,
        phone=?,
        address=?,
        disease=?
        WHERE patient_id=?
        """, (name, age, gender, phone, address, disease, pid))

        conn.commit()
        print("\nPatient Updated Successfully!")

    else:
        print("\nPatient ID Not Found.")

    conn.close()


# -----------------------------
# Delete Patient
# -----------------------------
def delete_patient():

    conn = sqlite3.connect("hospital.db")
    cursor = conn.cursor()

    pid = int(input("Enter Patient ID to Delete: "))

    cursor.execute("SELECT * FROM patient WHERE patient_id=?", (pid,))
    record = cursor.fetchone()

    if record:

        cursor.execute("DELETE FROM patient WHERE patient_id=?", (pid,))
        conn.commit()

        print("\nPatient Deleted Successfully!")

    else:
        print("\nPatient ID Not Found.")

    conn.close()
