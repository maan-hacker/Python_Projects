tasks = []

while True:
    print("\n----------------------")
    print("         Study Flow")
    print("----------------------")
    
    print("1. Add New Task")
    print("2. View All Tasks")
    print("3. Completed a Task")
    print("4. Delete a Task")
    print("5. View Subjects")
    print("6. Study Statistics")
    print("7. Exit")
    print("8. Edit a Task")
    print("9. Search Tasks")
    print("10. Filter Tasks by Subject")
    print("11. View Completed Tasks")

    choice = int(input("\nEnter your choice: "))

    if choice == 1:

        title = input("Enter task title: ")
        subject = input("Enter subject: ")

        task = {
            "id" : len(tasks) + 1,
            "title" : title,
            "subject" : subject,
            "completed" : False
        }

        tasks.append(task)

        print("\nTask added successfully!")

    elif choice == 2:

        if len(tasks) == 0:
            print("\nNo tasks found. Please add a task first.")

        else:
            print("\n---------- YOUR TASKS -----------")

            for task in tasks:
                print("Task ID: ", task["id"])
                print("Title: ", task["title"])
                print("Subject: ", task["subject"])

                if task["completed"]:
                    print("Status: Completed")
                else: 
                    print("Status: Pending")

            print("\n---------------------------------")


    elif choice == 3:

        if len(tasks) == 0:
            print("\nNo tasks available to complete.")

        else:
            task_id = int(input("\nEnter the Task ID you completed: "))

            found = False

            for task in tasks:

                if task["id"] == task_id:
                    if task["completed"]:
                        print("\nThis task is aleady completed!")

                    else:
                        task["completed"] = True
                        print("\nTask marked as completed successfully!")

                        found = True
                        break
            if not found:
                print("\nTask ID not found!")

    elif choice == 4:
        if len(tasks) == 0:
            print("\nNo task available to delete.")

        else:
            task_id = int(input("\nEnter the Task ID you want to delete: "))

            found = False

            for task in tasks:

                if task["id"] == task_id:
                    tasks.remove(task)
                    print("\nTask deleted successfully!")
                    found = True
                    break

            if not found:
                print("\nTask ID not found!")

    elif choice == 5:
        if len(tasks) == 0:
            print("\nNo subjects availble. Add some tasks first.")

        else:
            subjects = set()

            for task in tasks:
                subjects.add(task["subject"])

            print("\n---------- YOUR SUBJECTS ----------")

            for subject in subjects:
                print("-", subject)

            print("-------------------------------------")

    elif choice == 6:
        print("Study Statistics selected!")

    elif choice == 7:
        print("Thank you for using StudyFlow!")
        break;

    elif choice == 8:

        task_id = int(input("Enter Task ID to edit: "))
        found = False

        for task in tasks: 
            if task["id"] == task_id:

                print("\nCurrent Title: ", task["title"])
                print("Current Suject: ", task["subject"])

                new_title = input("\nEnter new title: ")
                new_subject = input("Enter new subject: ")

                task["title"] = new_title
                task["subject"] = new_subject

                print("\nTask updated successfully!")

                found = True
                break

        if not found:
            print("\nTask ID not found!")

        elif choice == 9:
            search_title = input("\nEnter task title to search: ")
            found = False

            for task in tasks:
                search_title = input("\nEnter task title to search: ")

                found = False

                for task in tasks:
                    if search_title.lower() == task["title"].lower():

                        print("\n---------- TASK FOUND ----------")

                        print("Task ID: ", task["id"])
                        print("Title: ", task["title"])
                        print("Subject: ", task["subject"])

                        if task["completed"]:
                            print("Status: Completed")
                        else:
                            print("Status: Pending")

                        found = True

                if not found: 
                    print("\nNo matching tasks found!")

        elif choice == 10:
            search_subject = input("\nEnter subject name: ")

            found = False

            for task in tasks:
                if search_subject.lower() == task["subject"].lower():

                    print("\n---------- MATCHING TASK ----------")

                    print("Task ID: ", task["id"])
                    print("Title: ", task["title"])
                    print("Subject: ", task["subject"])

                    if task["completed"]:
                        print("Status: Completed")
                    else:
                        print("Status: Pending")

                    found = True

            if not found: 
                print("\nNo tasks found for this subject!")


        elif choice == 11:
            found = False

            print("\n---------- COMPLETED TASKS ----------")

            for task in tasks:
                if task["completed"] == True:
                    print("\nTask ID: ", task["id"])
                    print("Title: ", task["title"])
                    print("Subject: ", task["subject"])

                    found = True

            if not found:
                print("\nNo completed tasks found!")

            print("--------------------------------------")

        else:
            print("Invalid choice! Please Try again.")