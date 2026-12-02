# Lab 2 · Flet Advanced 1: a working task list

[All labs](README.md) · [← Lab 1](lab-01-task-model.md) · **Lab 2** · [Lab 3 →](lab-03-real-app-layout.md)

> **Goal:** your task list on screen. You can add a task, mark each task done, and the app looks like yours.

> **Start from:** your Lab 1 code. Missed Lab 1? Ask for the checkpoint file in the chat.

<p align="center">
  <img src="images/lab2-add-and-tick.gif" width="720" alt="Animation: a task is typed into the field, Add is clicked, the new task appears in the list, then the first task is ticked and the counter changes to 1 of 3 done.">
</p>

---

## Steps

| # | Step | What you do |
| :-: | --- | --- |
| 1 | **List to screen** | One `ft.Column` holds the tasks. A `show()` function rebuilds its controls with a **list comprehension**, one row per task. |
| 2 | **Add a task** | A `TextField` and an **Add** button. The handler, nested inside `main`, reads `field.value`, creates a `Task`, appends it, clears the field and calls `show()`. |
| 3 | **Mark done** | Each row gets a checkbox with `data=task`. One shared handler uses `e.control.data` to call the task's method, then `show()`. |
| 4 | **Make it yours** | Add at least one personal touch (ideas below). |
| 5 | **Control tree** | Type your screen's tree in the chat, for example: `page → Column → Row → Checkbox, Text` |

### What happens when you tick a box

<p align="center">
  <img src="images/lab2-tick-flow.png" width="720" alt="Flow: you tick the checkbox, the on_change handler runs, e.control.data.complete() changes the task, show() rebuilds the rows, and the screen shows the change.">
</p>

### Your control tree

Before you type yours in the chat, compare it with this one:

<p align="center">
  <img src="images/lab2-control-tree.png" width="720" alt="A task list screen with coloured outlines next to its tree: page contains a Column, the Column contains three Rows, and each Row holds a Checkbox and a Text.">
</p>

---

## Make it yours

Pick at least one:

- **Your look:** an app title with your name, your colours, and your emoji on the done checkbox.
- **Progress:** a line like *"3 of 5 done"*, or a celebration message when everything is ticked.
- **An easter egg:** a secret task title that changes the theme or shows a surprise, like in the PT.
- **Your filter:** buttons for *Work / Startup / Personal*, built with a comprehension and an `if`.

---

## Done when

- [ ] The tasks are built with a comprehension, not copied out by hand.
- [ ] Adding a task makes it appear.
- [ ] Ticking a checkbox changes the **task object**, and the screen shows the change.
- [ ] You added one personal touch and can explain it.
- [ ] You can explain `e.control` and why the handler is nested.

---

## Stretch

- A **"show only open tasks"** filter inside the comprehension.
- Rewrite the comprehension as a **loop**, and say which version is clearer.

---

## Common snags

<details>
<summary><b>Click to open</b>, when you are stuck</summary>

| Symptom | Likely cause |
| --- | --- |
| The handler runs as soon as the app starts | `on_click=add()` with brackets calls the function right away. Pass it without brackets: `on_click=add`. |
| `UnboundLocalError` | You assign to a variable from outside the handler. |
| A tick disappears after the next `show()` | You changed the **control** instead of the **task**. Change the task, then rebuild. |
| Empty rows appear | You added a task with an empty title. Check `field.value` first. |
| Code from the internet doesn't match the slides | Old examples use `ElevatedButton`, or call `page.update()` after every line. |

</details>

---

## Explore: related Flet Studio projects

Use these to **compare after the lab**, not to copy during it.

- [To-do (declarative)](https://studio.flet.dev/gallery/example/apps/declarative/todo): the finished Lab 2 app (add a task, check it off, filter).
- [Checkbox events](https://studio.flet.dev/gallery/example/controls/material/checkbox/handling_events): a checkbox's `on_change` on its own, exactly what the done toggle uses.
- [ListView: dynamic items](https://studio.flet.dev/gallery/example/controls/core/list_view/autoscroll_and_dynamic_items): items added to a list while the app runs, like your Add button.

---

> **Next, in Lab 3:** better layouts, a second screen, and live data.

[All labs](README.md) · [← Lab 1](lab-01-task-model.md) · [Lab 3 →](lab-03-real-app-layout.md)
