# 📝 Python CLI To-Do List

A simple Python-based Command-Line Interface (CLI) application designed to help users organize, manage, and keep track of their daily tasks.

## 📌 About the Project

The Python CLI To-Do List is a beginner-friendly Python project that allows users to manage their daily activities directly from the terminal.

The program provides an interactive menu where users can add new tasks, view their existing tasks, mark tasks as completed, and remove tasks they no longer need.

It uses Python lists and dictionaries to store and manage task information while the program is running.

🎯 This project demonstrates fundamental Python programming concepts, including functions, loops, conditional statements, lists, dictionaries, and user input handling.

## ✨ Features

- ➕ **Add Tasks:** Allows users to add new tasks to their to-do list.
- 📋 **View Tasks:** Displays all available tasks with their completion status.
- ✅ **Mark Tasks as Completed:** Allows users to mark individual tasks as completed.
- 🗑️ **Remove Tasks:** Enables users to delete tasks from their list.
- 🔄 **Interactive Menu:** Provides a simple menu for navigating between different operations.
- ⚠️ **Input Validation:** Handles invalid task numbers and incorrect numerical inputs.
- 🐍 **Simple Implementation:** Developed using Python's built-in features without requiring external libraries.

## 🛠️ Technologies Used

- 🐍 Python 3
- 📦 Python Lists and Dictionaries
- 🔁 Python Loops and Conditional Statements
- ⚙️ Python Functions
- ⌨️ Python User Input and Output

## 📂 Project Structure

```text
Python-CLI-To-Do-List/
│
├── Main.py
├── README.md
└── LICENSE
```

## ⚙️ Getting Started

Follow these steps to download and run the project locally.

### Prerequisites

You will need:

- Python 3 installed on your computer.
- Git installed on your computer.
- A code editor such as Visual Studio Code (optional).

## 📥 Installation

### 1️⃣ Clone the Repository

Open your terminal or command prompt and run:

```bash
git clone https://github.com/BJomo001/Python-CLI-To-Do-List.git
```

### 2️⃣ Navigate to the Project Directory

```bash
cd Python-CLI-To-Do-List
```

### 3️⃣ Run the Program

Execute the following command:

```bash
python Main.py
```

Alternatively, use:

```bash
python3 Main.py
```

## 💻 How It Works

When the program starts, it displays an interactive menu containing five options.

1. ➕ **Add Task:** The user selects option 1 and enters a task. The task is added to the task list with an incomplete status.

2. 📋 **View Tasks:** The user selects option 2 to display all saved tasks alongside their completion status.

3. ✅ **Mark Task as Completed:** The user selects option 3, chooses a task number, and updates its status to completed.

4. 🗑️ **Remove Task:** The user selects option 4 and enters the task number they want to remove.

5. 🚪 **Exit:** The user selects option 5 to terminate the program.

The application continues displaying the menu until the user chooses to exit.

## 📸 Example Output

```text
---Welcome to the To-Do List CLI Program---

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Remove Task
5. Exit

Please enter your choice (1-5): 1

Enter the task you wish to add:
Complete Python Assignment

"Complete Python Assignment" has been added to your task list.

---Welcome to the To-Do List CLI Program---

1. Add Task
2. View Tasks
3. Mark Task as Completed
4. Remove Task
5. Exit

Please enter your choice (1-5): 2

---Your Tasks---

1. ❌ Complete Python Assignment
```

*Note: This is illustrative output. Actual results depend on the tasks entered by the user.*

## ⚠️ Important Notes

- 📌 Tasks are stored in memory using a Python list and dictionaries.
- 🔄 Task information is available only while the program is running.
- 💾 Tasks are not permanently saved to a file or database.
- ⚠️ Invalid task numbers and non-numerical inputs are handled by the program.
- 🚪 Exiting the application clears the tasks stored in memory.

## 🎓 Learning Objectives

Through this project, you will explore:

- 🐍 Basic Python programming.
- 📦 Lists and dictionaries.
- ⚙️ Defining and calling functions.
- 🔁 While loops and for loops.
- 🔀 Conditional statements.
- ⌨️ Handling user input.
- 🛡️ Input validation and exception handling.
- 📝 Building interactive command-line applications.

## 🚀 Future Improvements

Potential enhancements include:

- 💾 Implementing permanent task storage using text files or JSON.
- 📅 Adding task deadlines and due dates.
- 🔍 Adding task search functionality.
- ✏️ Allowing users to edit existing tasks.
- ⭐ Introducing task priorities such as Low, Medium, and High.
- 📊 Displaying statistics for completed and pending tasks.
- 🎨 Improving the command-line interface with colors and formatting.

## 🤝 Contributing

Contributions, suggestions, and feedback are welcome!

To contribute:

1. Fork this repository.
2. Create a new branch for your changes.
3. Commit your improvements.
4. Push your branch to GitHub.
5. Open a pull request describing your changes.

## 📜 License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for more information.

## 👨‍💻 Author

**BJomo001**

🐙 GitHub: [@BJomo001](https://github.com/BJomo001)

---

⭐ If you find this project interesting, consider giving the repository a star!

📝 Learning Python. Organizing Tasks. Building Productivity Tools.
