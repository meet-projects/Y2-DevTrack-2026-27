# Lab 1 · OOP: the Task model

[All labs](README.md) · **Lab 1** · [Lab 2 →](lab-02-working-task-list.md)

> **Goal:** a `Task` dataclass, made personal, with three task objects on the page.

> **Start from:** a new project folder and GitHub repo called `tasks-app`, set up as in the Setup Guide.

---

## Steps

| # | Step | What you do |
| :-: | --- | --- |
| 1 | **Set up** | Create `main.py` with a working `ft.run(main)` and run it. |
| 2 | **Model** | Write a `Task` dataclass with **3+ typed fields**, one with a default: `title: str`, `priority: int = 1`, `done: bool = False` |
| 3 | **Objects** | Make a list of **3 tasks** and show each one on the page with `ft.Text`. |
| 4 | **Methods** | `describe()` returns a line, like `[ ] Buy milk (priority 2)`. `complete()` sets `done` to `True`. Complete one task **before** you show the list. |
| 5 | **Make it yours** | Add at least one personal touch (ideas below). |
| 6 | **Save** | Commit and push. |

### One class, three objects

The dataclass is the blueprint. Every time you call `Task(...)` you get a new object with its own values.

<p align="center">
  <img src="images/lab1-class-and-objects.png" width="720" alt="A Task dataclass on the left with arrows to three separate Task objects on the right, each with its own title and priority.">
</p>

### What `complete()` does

Call it on one task before you build the screen, and that task's line changes.

<p align="center">
  <img src="images/lab1-complete.gif" width="720" alt="Animation: three task lines, then tasks[0].complete() is typed and the first line changes from [ ] to [x].">
</p>

---

## Make it yours

Pick at least one:

- **Your own field:** `category`, `emoji`, `for_who` or `due_day`.
- **Your own method:** `is_urgent()`, `bump_priority()` or `snooze()`.
- **Real tasks:** fill the list with real things from your week or your startup.
- **Your format:** make `describe()` look your way, with emoji, symbols or your own style.

---

## Done when

- [ ] The dataclass has three fields.
- [ ] Three tasks are visible, each built with `describe()`.
- [ ] One task shows as done because of `complete()`.
- [ ] You added one personal touch and can explain it.

---

## Stretch

Build a **`TaskCard` custom control** with `@ft.control`, like `ParrotCard` in the slides.

---

## Common snags

<details>
<summary><b>Click to open</b>, when you are stuck</summary>

| Symptom | Likely cause |
| --- | --- |
| Error about field order | A field **without** a default comes after one **with** a default. Put fields without defaults first. |
| `NameError: dataclass` | Missing `from dataclasses import dataclass`. |
| The page shows something odd instead of your line | You passed the whole object to `ft.Text` instead of `task.describe()`. |

</details>

---

## Explore: related Flet Studio projects

Read these **after** you write your own. Look for what they do differently.

- [To-Do app](https://studio.flet.dev/gallery/example/apps/todo): built from a `Task` class and a `TodoApp` class, the same idea as your Task model.
- [Calculator](https://studio.flet.dev/gallery/example/apps/calculator): each type of button is its own class. A model for the stretch custom control.

---

> **Next, in Lab 2:** your list of tasks becomes a real screen.

[All labs](README.md) · [Lab 2 →](lab-02-working-task-list.md)
