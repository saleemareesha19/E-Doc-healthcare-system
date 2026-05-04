import json
import os

# ===== BASE CLASS (Inheritance) =====
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        """To be overridden by subclasses (Polymorphism)"""
        return f"Name: {self.name}, Age: {self.age}"


# ===== PATIENT CLASS (Inheritance & Encapsulation) =====
class Patient(Person):
    def __init__(self, name, age, disease, history=None):
        super().__init__(name, age)
        self.disease = disease
        # Encapsulation: Keeping history protected with a leading underscore
        self._history = history if history else []

    def add_record(self, record):
        self._history.append(record)

    def get_history(self):
        return self._history

    # Polymorphism: Customizing display_info for Patients
    def display_info(self):
        return f"[Patient] {self.name} | Age: {self.age} | Condition: {self.disease}"


# ===== DOCTOR CLASS (Inheritance) =====
class Doctor(Person):
    def __init__(self, name, age, specialization):
        super().__init__(name, age)
        self.specialization = specialization

    # Polymorphism: Customizing display_info for Doctors
    def display_info(self):
        return f"[Doctor] Dr. {self.name} ({self.specialization})"


# ===== MAIN SYSTEM =====
class EdocSystem:
    def __init__(self):
        self.patients = []
        self.doctors = []
        self.load_data()

    def _get_valid_index(self, list_items, prompt):
        """Helper method to ensure we don't crash on bad inputs"""
        try:
            idx = int(input(prompt))
            if 0 <= idx < len(list_items):
                return idx
            print("❌ Invalid selection.")
        except ValueError:
            print("❌ Please enter a valid number.")
        return None

    def add_patient(self):
        name = input("Enter patient name: ")
        try:
            age = int(input("Enter age: "))
            disease = input("Enter disease: ")
            self.patients.append(Patient(name, age, disease))
            print(f"✅ Patient '{name}' added successfully!")
            self.save_data()
        except ValueError:
            print("❌ Invalid age. Patient not added.")

    def add_doctor(self):
        name = input("Enter doctor name: ")
        try:
            age = int(input("Enter age: "))
            spec = input("Enter specialization: ")
            self.doctors.append(Doctor(name, age, spec))
            print(f"✅ Dr. {name} added to the system!")
            self.save_data()
        except ValueError:
            print("❌ Invalid age. Doctor not added.")

    def list_all(self, target_list):
        if not target_list:
            print("No records found.")
            return False
        for i, item in enumerate(target_list):
            print(f"{i}. {item.display_info()}")
        return True

    def book_appointment(self):
        if not self.patients or not self.doctors:
            print("❌ Error: You need both patients and doctors in the system.")
            return

        print("\n--- Select Patient ---")
        self.list_all(self.patients)
        p_idx = self._get_valid_index(self.patients, "Enter patient index: ")
        
        if p_idx is not None:
            print("\n--- Select Doctor ---")
            self.list_all(self.doctors)
            d_idx = self._get_valid_index(self.doctors, "Enter doctor index: ")
            
            if d_idx is not None:
                date = input("Enter appointment date (DD/MM/YYYY): ")
                record = f"📅 Appointment with Dr. {self.doctors[d_idx].name} on {date}"
                self.patients[p_idx].add_record(record)
                print("✅ Appointment successfully booked!")
                self.save_data()

    def generate_bill(self):
        print("\n--- Billing Section ---")
        if not self.list_all(self.patients): return
        idx = self._get_valid_index(self.patients, "Select patient index for billing: ")
        
        if idx is not None:
            patient = self.patients[idx]
            amount = float(input("Enter base consultation fee: Rs "))
            
            # Logic: Discount for new patients (no history)
            discount = 0.20 if len(patient.get_history()) == 0 else 0
            final_price = amount * (1 - discount)
            
            if discount > 0:
                print(f"🎉 First-time visit! 20% discount applied.")
            
            print(f"💰 Total Bill: Rs {final_price}")
            patient.add_record(f"💰 Paid Bill: Rs {final_price}")
            self.save_data()

    # ===== NEW SURVEY FEATURE =====
    def take_survey(self):
        print("\n--- 📋 PATIENT SATISFACTION SURVEY ---")
        name = input("Your Name: ")
        rating = input("Rate our service (1-5 stars): ")
        feedback = input("Any comments for improvement?: ")
        
        survey_entry = f"Name: {name} | Rating: {rating}* | Feedback: {feedback}\n"
        with open("surveys.txt", "a") as f:
            f.write(survey_entry)
        print("🙏 Thank you for your feedback! It helps us grow.")

    def show_history(self):
        if not self.list_all(self.patients): return
        idx = self._get_valid_index(self.patients, "Select patient index: ")
        if idx is not None:
            patient = self.patients[idx]
            print(f"\n📋 MEDICAL HISTORY: {patient.name.upper()}")
            history = patient.get_history()
            if not history:
                print("No previous records.")
            else:
                for record in history:
                    print(f"  > {record}")

    def save_data(self):
        data = []
        for p in self.patients:
            data.append({
                "name": p.name,
                "age": p.age,
                "disease": p.disease,
                "history": p.get_history()
            })
        with open("data.json", "w") as f:
            json.dump(data, f, indent=4)

    def load_data(self):
        if os.path.exists("data.json"):
            try:
                with open("data.json", "r") as f:
                    data = json.load(f)
                    for p in data:
                        self.patients.append(Patient(p["name"], p["age"], p["disease"], p["history"]))
            except:
                print("⚠️ Error loading previous data. Starting fresh.")


# ===== STYLIZED MENU =====
def main():
    system = EdocSystem()

    while True:
        print("\n" + "═"*45)
        print("        🏥 E-DOC HEALTHCARE SYSTEM")
        print("═"*45)
        print(" 1. ➕ Add Patient         2. 👨‍⚕️ Add Doctor")
        print(" 3. 📑 List Patients      4. 🩺 List Doctors")
        print(" 5. 📅 Book Appointment   6. 💰 Generate Bill")
        print(" 7. 📜 Patient History    8. 📋 Take Survey")
        print(" 9. 🚪 Exit")
        print("═"*45)

        choice = input("Select an option: ")

        if choice == "1": system.add_patient()
        elif choice == "2": system.add_doctor()
        elif choice == "3": system.list_all(system.patients)
        elif choice == "4": system.list_all(system.doctors)
        elif choice == "5": system.book_appointment()
        elif choice == "6": system.generate_bill()
        elif choice == "7": system.show_history()
        elif choice == "8": system.take_survey()
        elif choice == "9":
            print("👋 Thank you for using E-DOC. Stay Healthy!")
            break
        else:
            print("❌ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()