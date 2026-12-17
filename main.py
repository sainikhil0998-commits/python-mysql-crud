
from operations.actions import (
    insert,
    update,
    delete_record,
    display_record_by_id,
    display_all_records
)


def main():

    print("Operations")
    print("1. Insert record")
    print("2. Update record")
    print("3. Delete record")
    print("4. Display record by id")
    print("5. Display all records")

    choice = int(input("Enter the choice: "))

    if choice == 1:

        id = int(input("Enter the id: "))
        name = input("Enter the name: ")
        sal = int(input("Enter the salary: "))

        insert(id, name, sal)

    elif choice == 2:

        id = int(input("Enter the id: "))
        sal = int(input("Enter the salary: "))

        update(id, sal)

    elif choice == 3:

        id = int(input("Enter the id: "))

        delete_record(id)

    elif choice == 4:

        id = int(input("Enter the id: "))

        display_record_by_id(id)

    elif choice == 5:

        display_all_records()

    else:

        print("Invalid choice")


main()
