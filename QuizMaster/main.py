quizzes = []
quiz_topics = set()
quiz_results = []

while True:

    print("\n----------------------------------")
    print("             QUIZMASTER")
    print("------------------------------------")
    print("1. Create New Quiz")
    print("2. View Available Quizzes")
    print("3. Add Questions to Quiz")
    print("4. Attempt a Quiz")
    print("5. View Quiz Results")
    print("6. View Performance Statistics")
    print("7. Search Questions")
    print("8. View Quiz Topics")
    print("9. Delete a Quiz")
    print("10. Exit")
    print("------------------------------------")

    choice = int(input("Enter your choice: "))

    if choice == 1:         # - Creation of a Quiz
        # Quiz Title & Subject 
        quiz_title = input("\nEnter quiz title: ")
        subject = input("Enter Subject: ")

        quiz = {       # - Dictionary of Quiz
            "id" : len(quizzes) + 1,
            "title" : quiz_title, 
            "subject" : subject, 
            "questions" : []
        }

        quizzes.append(quiz) # Push to quizzes array
        quiz_topics.add(subject) # push subject to quiz_topics

        # Successfull Congratulations!
        print(f"\nQuiz '{quiz_title}' created successfully!")

    elif choice == 2:       # - Display Available Quizzes
        if len(quizzes) == 0:
            print("\nNo quizzes availabe.")
        else:
            print("\n---------- AVAILABLE QUIZZES ----------")

            for quiz in quizzes:
                print(f"\nQuiz ID: {quiz["id"]}")
                print(f"Title: {quiz["title"]}")
                print(f"Subject: {quiz["subject"]}")
                print(f"Questions: {len(quiz['questions'])}")

            print("-----------------------------------------")

    elif choice == 10:      # - Exit Program
        print("\nThank you for using QuizMaster!")
        break

    elif choice == 3:       # - For Addition of questions to Quiz
        if len(quizzes) == 0:
            print("\nNo quizzes available. Create a quiz first.")
        else:
            print("\n----------- AVAILABLE QUIZZES ----------")

            for quiz in quizzes: 
                print(f"TASK ID: {quiz['id']} | Title: {quiz['title']}")

            quiz_id = int(input("\nEnter Quiz ID: "))
            selected_quiz = None

            for quiz in quizzes:
                if quiz["id"] == quiz_id:
                    selected_quiz = quiz
                    break

            if selected_quiz is None:
                print("\nInvalid Quiz ID.")
            else:
                question_text = input("\nEnter your question: ")

                options = []

                for i in range(4):
                    option = input(f"Enter option {i + 1}: ")
                    options.append(option)

                correct_answer = int(input("Enter correct option number (1 - 42): "))

                if correct_answer < 1 or correct_answer > 4:
                    print("\nInvalid option number. Question not added.")
                else:
                    question = {
                        "question": question_text,
                        "option": options,
                        "correct_answer": correct_answer
                    }

                    selected_quiz["questions"].append(question)

                    print("\nQuestion added successfully!")

    elif choice == 4:       # - For attempting a quiz
        if len(quizzes) == 0:
            print("\nNo quizzes available.")
        else:
            print("\n---------- AVAILABLE QUIZZES ----------")

            for quiz in quizzes:
                print(f"{quiz['id']}. {quiz['title']} {quiz['subject']}")

            quiz_id = int(input("\nEnter Quiz ID to attemtp: "))
            found = False

            for quiz in quizzes:
                if quiz["id"] == quiz_id:
                    found = True

                    if len(quiz["questions"]) == 0:
                        print("\nThis quiz has no questions yet.")
                        break

                    score = 0
                    total_questions = len(quiz["questions"])

                    print(f"\nStarting Quiz: {quiz['title']}")
                    print("---------------------------------")

                    for index, question in enumerate(quiz["questions"]):
                        print(f"\nQuestion {index + 1}: {question['question']}")

                        for option_index, option in enumerate(question["options"]):
                            print(f"{option_index + 1}. {option}")

                        answer = int(input("Your answer (1-4): "))

                        if answer == question["correct_answer"]:
                            print("Correct!")
                            score += 1
                        else:
                            print("Incorrect!")

                    percentage = (score / total_questions) * 100

                    print("\n---------- QUIZ RESULT ----------")
                    print(f"Quiz: {quiz['title']}")
                    print(f"Score: {score}/{total_questions}")
                    print(f"Percentage: {percentage:.2f}%")
                    print("-----------------------------------")

                    result = {      # dictionary
                        "quiz_id" : quiz["id"],
                        "quiz_title" : quiz["title"], 
                        "score": score,
                        "total_questions": total_questions,
                        "percentage": percentage

                    }

                    quiz_results.append(result)
                    break

                if not found:
                    print("\nQuiz ID not found!")

                            
    

    else:
        print("\nThis feature is not available yet.")