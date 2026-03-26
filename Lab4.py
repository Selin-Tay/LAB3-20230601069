number_of_task = int(input("Enter the number of tasks: "))

tasks = {}

for task in range(0, number_of_task):
    taskName = input("Enter the task name: ")
    numDependencies = int(input(f"How many dependencies for {taskName}:  " ))
    depList = []

    for dep in range(0, numDependencies):
        depNames = input(f"Enter dependency {dep+1}: ")
        depList.append(depNames)

    tasks[taskName] = depList
print(tasks)

print("INITIAL TASKS (no dependencies): ")
initList = []
for task in tasks:
    if not tasks[task]:
        initList.append(task)
        print(task)

if not initList:
    print("None")

execOrder = []
compTask = set()

print("EXECUTION ORDER: ")
step = 1

while len(compTask) < len(tasks):
    done = False

    for task in tasks:  # looking all tasks
        if task not in compTask:  # if not done before
            finishedDeps = True   # control the all dep are finished

            for dep in tasks[task]:
                if dep not in compTask:
                    finishedDeps = False  # if it is not possible to finish all deps, there is a circle
                    break

            if finishedDeps:  # if all deps are finished, activate
                print("Step ", step, ": ", task)
                step += 1
                execOrder.append(task)
                compTask.add(task)
                done = True  # we did sth, there is no circular

    if not done:
        print("\n No task can be started.")
        print("\n ERROR: Circular dependency detected!")
        print("These tasks could not be completed: ")

        for t in tasks:
            if t not in compTask:
                print(t)

if len(compTask) == len(tasks):
    print("\n ALL TASKS COMPLETED SUCCESSFULLY")







