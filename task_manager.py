class Task:
    def __init__(self, task_id, title, description):
        self.task_id = task_id
        self.title = title
        self.description = description
        self.__completed = False

    def mark_completed(self):
        self.__completed = True

    def is_completed(self):
        return self.__completed

    def display_task(self):
        status = "Completed" if self.__completed else "Pending"

        print(f"\nTask ID: {self.task_id}")
        print(f"Title: {self.title}")
        print(f"Description: {self.description}")
        print(f"Status: {status}")


class TaskManager:
    def __init__(self):
        self.tasks = []

    def add_task(self, task):
        if self.find_task(task.task_id):
            print("Task ID already exists!")
            return

        self.tasks.append(task)
        print("Task added successfully!")

    def find_task(self, task_id):
        for task in self.tasks:
            if task.task_id == task_id:
                return task

        return None

    def complete_task(self, task_id):
        task = self.find_task(task_id)

        if task is None:
            print("Task not found!")
            return

        task.mark_completed()
        print("Task marked as completed!")

    def delete_task(self, task_id):
        task = self.find_task(task_id)

        if task is None:
            print("Task not found!")
            return

        self.tasks.remove(task)
        print("Task deleted successfully!")

    def display_tasks(self):
        if not self.tasks:
            print("No tasks available.")
            return

        for task in self.tasks:
            task.display_task()

    def show_statistics(self):
        completed = 0
        pending = 0

        for task in self.tasks:
            if task.is_completed():
                completed += 1
            else:
                pending += 1

        print("\nTASK STATISTICS")
        print(f"Total Tasks: {len(self.tasks)}")
        print(f"Completed: {completed}")
        print(f"Pending: {pending}")


# Main program

manager = TaskManager()

task1 = Task(
    1,
    "Learn Python OOP",
    "Understand classes and objects."
)

task2 = Task(
    2,
    "Practice DSA",
    "Solve basic array problems."
)

task3 = Task(
    3,
    "Learn NumPy",
    "Understand NumPy arrays."
)


manager.add_task(task1)
manager.add_task(task2)
manager.add_task(task3)


print("\nALL TASKS")
manager.display_tasks()


print("\nCOMPLETING TASK")
manager.complete_task(1)


print("\nTASK STATISTICS")
manager.show_statistics()


print("\nDELETING TASK")
manager.delete_task(2)


print("\nFINAL TASK LIST")
manager.display_tasks()

manager.show_statistics()