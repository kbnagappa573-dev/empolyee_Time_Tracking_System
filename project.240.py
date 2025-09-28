import time

employee_list = {
    "101": "Nithin",
    "102": "Ameer",
    "103": "Harsha",
    "104": "Nidhish",
    "105": "Gagan",
    "106": "Nithis",
    "107": "Kartik",
    "108": "Pawan",
    "109": "Vishnu",
    "110": "Ameer"
}

time_logs = {}
ADMIN_PASSWORD = "admin123"

def main():
    while True:
        print("\n--- Employee Time Tracking ---")
        print("1. Clock In")
        print("2. Clock Out")
        print("3. Show Report")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            emp_id = input("Enter Employee ID: ")
            clock_in(emp_id)
        elif choice == "2":
            emp_id = input("Enter Employee ID: ")
            clock_out(emp_id)
        elif choice == "3":
            show_report()
        elif choice == "4":
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")


def clock_in(emp_id):
    if emp_id not in employee_list:
        print("Invalid Employee ID!")
        return

    if emp_id in time_logs and time_logs[emp_id][1] is None:
        print(f"{employee_list[emp_id]} is already clocked in!")
    else:
        clock_in_time = time.time()
        time_logs[emp_id] = [clock_in_time, None, (0, 0)]  # hours, minutes tuple
        print(f"{employee_list[emp_id]} clocked in at {time.ctime(clock_in_time)}")


def clock_out(emp_id):
    if emp_id not in employee_list:
        print("Invalid Employee ID!")
        return

    if emp_id not in time_logs:
        print(f"{employee_list[emp_id]} has not clocked in yet!")
        return

    if time_logs[emp_id][1] is not None:
        print(f"{employee_list[emp_id]} has already clocked out.")
        return

    clock_out_time = time.time()
    clock_in_time = time_logs[emp_id][0]
    total_seconds = clock_out_time - clock_in_time
    hours = int(total_seconds // 3600)
    minutes = int((total_seconds % 3600) // 60)

    time_logs[emp_id][1] = clock_out_time
    time_logs[emp_id][2] = (hours, minutes)

    if hours > 0:
        print(f"{employee_list[emp_id]} clocked out at {time.ctime(clock_out_time)}")
        print(f"Total hours worked: {hours} hour(s) {minutes} minute(s)")
    else:
        print(f"{employee_list[emp_id]} clocked out at {time.ctime(clock_out_time)}")
        print(f"Total hours worked: {minutes} minute(s)")


def show_report():
    pwd = input("Enter admin password to view the report: ")
    if pwd != ADMIN_PASSWORD:
        print("Incorrect password! Access denied.")
        return

    print("\n--- Employee Report ---")
    for emp_id, emp_name in employee_list.items():
        if emp_id in time_logs:
            in_time = time.ctime(time_logs[emp_id][0]) if time_logs[emp_id][0] else "N/A"
            out_time = time.ctime(time_logs[emp_id][1]) if time_logs[emp_id][1] else "N/A"
            hours, minutes = time_logs[emp_id][2] if time_logs[emp_id][2] else (0, 0)

            if hours > 0:
                worked_time = f"{hours} hour(s) {minutes} minute(s)"
            else:
                worked_time = f"{minutes} minute(s)"

            print(f"Employee {emp_id} - {emp_name} | In: {in_time} | Out: {out_time} | Hours: {worked_time}")

            if time_logs[emp_id][1] is None:
                print(f"⚠ WARNING: {emp_name} has not clocked out yet!")
        else:
            print(f"Employee {emp_id} - {emp_name} | In: N/A | Out: N/A | Hours: 0")


main()
