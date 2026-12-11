from src.data_manager import load_data, add_record, add_dataset

def main():
    while True:
        print("\n--- Salary Dataset Management ---")
        print("1. View dataset")
        print("2. Add employee record")
        print("3. Import new CSV dataset")
        print("4. Exit")

        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                print(load_data().to_string(index=False))

            elif choice == "2":
                record = {
                    "experience": float(input("Experience: ")),
                    "education": input("Education: "),
                    "job_role": input("Job role: "),
                    "salary": float(input("Salary: "))
                }
                total = add_record(record)
                print(f"Record saved. Total records: {total}")

            elif choice == "3":
                file_path = input("Enter CSV file path: ")
                total = add_dataset(file_path)
                print(f"Dataset imported. Total records: {total}")

            elif choice == "4":
                print("Exiting application.")
                break

            else:
                print("Invalid choice.")

        except Exception as error:
            print(f"Error: {error}")

if __name__ == "__main__":
    main()
