from task import Task
from exceptions import TaskNotFoundError

_tasks: list[Task] = []

def add_task(title,description=None,task_type=None,start_date=None,end_date=None,):
    task = Task(
        title=title,
        description=description,
        task_type=task_type,
        start_date=start_date,
        end_date=end_date,
    )

    _tasks.append(task)

    return task.to_dict()


def update_task(code, **updates):
    for task in _tasks:
        if task.code == code:
            for key, value in updates.items():
                if hasattr(task, key) and value is not None:
                    setattr(task, key, value)
            return task.to_dict()
    raise TaskNotFoundError(code)

def delete_task(code):
    for i in range(len(_tasks)):
        if _tasks[i].code == code:
            del _tasks[i]
            return {"deleted": code}
    raise TaskNotFoundError(code)


def get_tasks(status=None, task_type=None, start_date=None, end_date=None):
    filtered_tasks = _tasks

    if status:
        filtered_tasks = [t for t in filtered_tasks if t.status == status]
    if task_type:
        filtered_tasks = [t for t in filtered_tasks if t.task_type == task_type]
    if start_date:
        filtered_tasks = [t for t in filtered_tasks if t.start_date >= start_date]
    if end_date:
        filtered_tasks = [t for t in filtered_tasks if t.end_date <= end_date]

    return [t.to_dict() for t in filtered_tasks] 

