class TodoItem:
    def __init__(self, title):
        self.title = title
        self.done = False

    def complete(self):
        self.done = True

    def __repr__(self):
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"


todos = [
    TodoItem("Install Python"),
    TodoItem("Set up GitHub"),
    TodoItem("Finish Task 0.2"),
]

todos[0].complete()
todos[1].complete()

for item in todos:
    print(item)

remaining = [t for t in todos if not t.done]
print(f"\n{len(remaining)} task(s) left")