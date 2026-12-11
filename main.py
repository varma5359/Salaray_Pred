from src.data_manager import load_data, add_record, add_dataset
from src.pipeline import run_pipeline
from src.predict import predict_salary

def main():
    while True:
        print("\n========== SALARY PREDICTION SYSTEM ==========")
        print("1. View employee dataset")
        print("2. Add employee record")
        print("3. Import employee CSV dataset")
        print("4. Run automated training pipeline")
        print("5. Predict salary")
        print("6. Exit")

        choice = input("Enter your choice: ").strip()

        try:
            if choice == "1":
                print(load_data().to_string(index=False))

            elif choice == "2":
                record = {
                    "experience": float(input("Experience (years): ")),
                    "education": input("Education: ").strip(),
                    "job_role": input("Job role: ").strip(),
                    "salary": float(input("Salary: "))
                }
                total = add_record(record)
                print(f"Record saved. Total records: {total}")

            elif choice == "3":
                file_path = input("Enter CSV file path: ").strip()
                total = add_dataset(file_path)
                print(f"Dataset imported. Total records: {total}")

            elif choice == "4":
                run_pipeline()

            elif choice == "5":
                record = {
                    "experience": float(input("Experience (years): ")),
                    "education": input("Education: ").strip(),
                    "job_role": input("Job role: ").strip()
                }
                salary = predict_salary(record)
                print(f"Predicted salary: {salary:,.2f}")

            elif choice == "6":
                print("Thank you for using Salary Prediction System.")
                break

            else:
                print("Invalid choice. Please select 1 to 6.")

        except Exception as error:
            print(f"Unable to complete the operation: {error}")

if __name__ == "__main__":
    main()
