tasks = [] # for storing task dictionaries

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
    print("12. View Pending Tasks")
    print("13. Count Tasks by Subject")
    print("14. View Tasks Sorted by Subject")
    print("15. Sort Tasks by Completion Status")
    print("16. View Most Recently Added Task")
    print("17. View Oldest Added Task")
    print("18. Subject with Most Tasks")
    print("19. Subject with Fewest Tasks")
    print("20. View Tasks in Reverse Order")




    choice = int(input("\nEnter your choice: "))

    if choice == 1:     # Add new Task
        # Take input for title & subject
        title = input("Enter task title: ")
        subject = input("Enter subject: ")


        task = {    # Dictionary
            "id" : len(tasks) + 1,
            "title" : title,
            "subject" : subject,
            "completed": False
        }

        tasks.append(task)

        print("\nTask added successfully!")

    elif choice == 2:   # View All Tasks
        if len(tasks) == 0:
            print("\nNo task found. Please add a task first.")

        else: 
            print("\n---------- YOUR TASKS ----------")

            for task in tasks:
                #Display the task
                print("Task ID: ", task["id"])
                print("Title: ", task["title"])
                print("Subject: ", task["subject"])

                if task["completed"]:
                    print("Status: Completed")
                else:
                    print("Status: Pending")

            print("\n--------------------------------")

    elif choice == 3:   # To mark task completion

        if len(tasks) == 0:
            print("\nNo Task available to complete.")

        else:
            task_id = int(input("\nEnter the Task ID you completed: "))
            found = False

            for task in tasks:
                if task["id"] == task.id:
                    if task["completed"]:
                        print("\nThis task is already completed!")

                    else:
                        task["completed"] = True
                        print("\nTask marked as completely successfully!")

                        found = True
                        break
            if not found:
                print("\nTask ID not found")

    elif choice == 4:   # Deletion!
        if len(tasks) == 0:
            print("\nNo task available to delete.")

        else:
            task_id = int(input("\nEnter the Task ID you want to delete: "))
            found = False

            for task in tasks:
                if task['id'] == task_id:
                    tasks.remove(task)
                    print("\nTask deleted successfully!")
                    found = True
                    break
            if not found:
                print("\nTask ID not found!")

    elif choice == 5:   # View Subjects
        if len(tasks) == 0:
            print("\nNo subjects available. Add some tasks first.")

        else:
            # - Create a set of subjects
            subjects = set()

            for task in tasks:
                subjects.add(task["subject"])

            print("\n---------- YOUR SUBJECTS ----------")

            for subject in subjects:
                print("-", subject)

            print("-------------------------------------")

    elif choice == 6:   # Study Statistics
        total_tasks = len(tasks)

        completed_tasks = 0
        pending_tasks = 0

        for task in tasks:
            if task["completed"]:
                completed_tasks += 1
            else:
                pending_tasks += 1

        print("\n----------- STUDY STATISTICS -----------")

        print("Total Tasks: ", total_tasks)
        print("Completed Tasks: ", completed_tasks)
        print("Pending Tasks: ", pending_tasks)

        if total_tasks > 0:
            percentage = (completed_tasks / total_tasks) * 100
            print("Completion Percentage: ", percentage, "%")

        else:
            print("Completion Percentage: 0%")

        print("-----------------------------------------")

    elif choice == 7:   # Exit Program
        print("Thank you for using StudyFlow!")
        break

    elif choice == 8:   # Update a Task
        task_id = int(input("Enter Task ID to edit: "))
        found = False

        for task in tasks:
            if task["id"]  == task_id:

                # - Print Current values
                print("\nCurrent Title: ", task["title"])
                print("\nCurrent Subject: ", task["subject"])

                # - Input new title & subject values
                new_title = input("\nEnter new title: ")
                new_subject = input("\nEnter new subject: ")

                # - Update new title & subject
                task["title"] = new_title
                task["subject"] = new_subject

                print("\nTask updated Successfully!")
                fount = True
                break
        if not found:
            print("\nTask ID not found!")

    elif choice == 9:   # Search Tasks
        search_title = input("\nEnter task title to search: ")
        found = False

        for task in tasks:
            if search_title.lower() == task["title"].lower():

                print("\n---------- TASK FOUND ----------")

                #Display Task
                print("Task ID: ", task["id"])
                print("Title: ", task["title"])
                print("Subject: ", task["subjject"])

                if task["completed"]:
                    print("Status: Completed")
                else:
                    print("Status: Pending")

                found = True
                break
        if not found:
            print("\nNo matching tasks found!")

    elif choice == 10:      #Filter tasks by subject
        search_subject = input("\nEnter subject name: ")
        found = False

        for task in tasks:
            if search_subject.lower() == task["subject"].lower():

                print("\n---------- Matching TASK ----------")

                # Display Matching Tasks
                print("Task ID: ", task["id"])
                print("Title: ", task["title"])
                print("Subject: ", task["subject"])

                if task["completed"]:
                    print("Status: Completed")
                else:
                    task["Status: Pending"]

                found = True
                break
        if not found:
            print("\nNo tasks found for this subject.")

    elif choice == 11: # Vew Completed Tasks
        found = False 

        print("\n---------- COMPLETED TASKS ----------")

        for task in tasks:
            if task["completed"] == True:

                # Display Task
                print("\nTask ID: ", task["id"])
                print("Title: ", task["title"])
                print("Subject: ", task["subject"])

                found = True
                break
        if not found: 
            print("\n No completed task found!")

        print("---------------------------------------")

    elif choice == 12:
        found = False

        print("\n---------- PENDING TASKS ----------")

        for task in tasks:
            if not task["completed"]:

                # Display Task
                print("\nTask ID: ", task["id"])
                print("Title: ", task["title"])
                print("Subject: ", task["subject"])
                found = True

        if not found:
            print("\nNo pending tasks found!")

        print("---------------------------------------")

    elif choice == 13:
        subject_counts = {}

        for task in tasks:
            subject = task["subject"]

            if subject in subject_counts:
                subject_counts[subject] += 1
            else:
                subject_counts[subject] = 1

        print("\n---------- TASKS BY SUBJECT ----------")

        if len(subject_counts) == 0:
            print("No task available.")
        else:
            for subject, count in subject_counts.items():
                print(f"{subject}: {count} tasks")

        print("--------------------------------------")

    elif choice == 14:
        if len(tasks) == 0:
            print("\nNo tasks available to sort.")
        else:
            sorted_tasks = sorted(tasks, key=lambda task: task["subject"].lower())

            print("\n---------- TASKS SORTED BY SUBJECTED ----------")

            for task in sorted_tasks:
                status = "Completed" if task["completed"] else "Pending"

                print(f"\nTask ID: {task["id"]}")
                print(f"Title: {task["title"]}")
                print(f"Subject: {task["subject"]}")
                print(f"Status: {status}")

            print("-------------------------------------------------")

    elif choice == 15:
        if len(tasks) == 0:
            print("\nNo tasks available to sort.")
        else:
            sorted_tasks = sorted(tasks, key=lambda task: task["completed"])

            print("\n---------- TASKS BY COMPLETION STATUS ----------")

            for task in sorted_tasks:
                status = "Completed" if task["completed"] else "Pending"

                # Display Task

                print(f"\nTask ID: {task["id"]}")
                print(f"Title: {task["title"]}")
                print(f"Subject: {task["subject"]}")
                print(f"Status: {task["status"]}")

            print("-------------------------------------------------")

    elif choice == 16:
        if len(tasks) == 0:
            print("\nNo tasks available.")
        else:
            latest_task = task[-1]

            print("\n---------- MOST RECENT TASK ----------")
            print(f"Task ID: {latest_task["id"]}")
            print(f"Title: {latest_task["title"]}")
            print(f"Subjects: {latest_task["subject"]}")

            status = "Completed" if latest_task["completed"] else "Pending"
            print(f"Status: {status}")

            print("----------------------------------------")

    elif choice == 17:
        if len(tasks) == 0:
            print("\nNo tasks available.")
        else:
            oldest_task = task[0]

        # Display Task

        print("\n----------- OLDEST TASK -----------")
        print(f"Task ID: {oldest_task["id"]}")
        print(f"Title: {oldest_task["title"]}")
        print(f"Subject: {oldest_task['subject']}")

        status = "Completed" if oldest_task['completed'] else "Pending"
        print(f"Status: {status}")

        print("------------------------------------")

    elif choice == 18:
        if len(tasks) == 0:
            print("No task available.")
        else:
            subject_counts = {}     # Empty dictionary

            for task in tasks:
                subject = task["subject"]

                if subject in subject_counts:
                    subject_counts[subject] += 1
                else:
                    subject_counts[subject] = 1

            max_subject = max(subject_counts, key=subject_counts.get)

            print("\n---------- SUBJECT WITH MOST TASKSs ----------")
            print(f"Subject: {max_subject}")
            print(f"Total Tasks: {subject_counts[max_subject]}")
            print("------------------------------------------------")

    elif choice == 19:
        if len(tasks) == 0:
            print("\nNo task available.")
        else:
            subject_counts = {}

            for task in tasks:
                subject = task["subject"]

                if subject in subject_counts:
                    subject_counts[subject] += 1
                else:
                    subject_counts[subject] = 1

            min_subject = min(subject_counts, key=subject_counts.get)

            print("\n----------- SUBJECT WITH FEWEST TASKS ----------")
            print(f"Subject: {min_subject}")
            print(f"Total Tasks: {subject_counts[min_subject]}")
            print("--------------------------------------------------")

    elif choice == 20:
        if len(tasks) == 0:
            print("\nNo task available.")
        else:
            print("\n---------- TASKS (NEWEST FIRST) ----------")

            for task in reversed(tasks):
                status = "Completed" if task["completed"] else "Pending"

                # Display Task
                print(f"\nTask ID: {task["id"]}")
                print(f"Title: {task["title"]}")
                print(f"Subject: {task["subject"]}")
                print(f"Status: {status}")

            print("--------------------------------------------")

    


    else:
        print("Invalid choice! Please Try Again.")

