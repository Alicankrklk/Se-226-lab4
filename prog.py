Task_Num=int(input('Enter number of tasks: '))
Dictionary= {}
for a in range(0,Task_Num):
    Task_Name=(input("Enter task name: "))
    print("How many dependencies for ",Task_Name,"? ",end="")
    Dependency_num=int(input())
    dependencies =[]

    for b in range(0,Dependency_num):
        print("Enter dependency ",(b+1),": ",end="")
        dependencies.append(input())

    Dictionary[Task_Name] = dependencies

print("TASK STRUCTURE:")
for c in Dictionary.keys():
    print(c," -> ",Dictionary.get(c))

print("INITIAL TASKS (no dependencies):")
for d in Dictionary.keys():
    if len(Dictionary[d]) == 0:
        print(d,)

print("EXECUTION ORDER:")
completed = set()
step = 1

while len(completed) < len(Dictionary):
    ready_tasks = []

    for task in Dictionary:
        if task not in completed:
            count = 0

            for dep in Dictionary[task]:
                if dep in completed:
                    count += 1

            if count == len(Dictionary[task]):
                ready_tasks.append(task)

    if len(ready_tasks) == 0:
        print("No task can be started.\n")
        print("ERROR: Circular dependency detected!")
        print("These tasks could not be completed:")

        for task in Dictionary:
            if task not in completed:
                print(task)
        break

    for task in ready_tasks:
        print("Step", step, ":", task)
        completed.add(task)
        step += 1


print("\nALL TASKS COMPLETED SUCCESSFULLY")