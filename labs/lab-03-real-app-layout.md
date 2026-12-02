# Lab 3 · Flet Advanced 2: a real app layout

[All labs](README.md) · [← Lab 2](lab-02-working-task-list.md) · **Lab 3** · [Lab 4 →](lab-04-tasks-that-stay.md)

> **Goal:** your tasks as cards in a grid that fits any screen, a second screen for adding tasks, and one piece of live data from the internet.

> **Start from:** your Lab 2 code. Install `httpx` **before** the session:
>
> ```bash
> pip install httpx
> ```

---

## Steps

| # | Step | What you do |
| :-: | --- | --- |
| 1 | **Lay it out** | Each task becomes a card: a `Container` with padding, a colour and rounded corners, holding a `Column` (title on top) and a `Row` (details side by side). A `Stack` adds a small badge to high-priority tasks. |
| 2 | **Make it responsive** | Put the cards in a `ResponsiveRow` with `col={"sm": 12, "md": 6, "lg": 4}`. Resize the window and watch the grid change. |
| 3 | **Add a second screen** | Move the `TextField` and **Add** button to an `/add` screen. `on_route_change` builds the views, `page.navigate("/add")` opens it, and `on_view_pop` makes Back work. After adding, return to the list. |
| 4 | **Fetch something live** | A **"Suggest a task"** button with an `async` handler. Show *"Loading…"* (call `update()`, since you are mid-handler), `await` the API call with a timeout, add the result as a task, and show a friendly message if it fails. |
| 5 | **Make it yours** | Add at least one personal touch (ideas below). |

### Step 1: anatomy of a card

<p align="center">
  <img src="images/lab3-card-anatomy.png" width="720" alt="One task card with labels: the Container gives padding, colour and rounded corners; a Column puts the title on top; a Row lays the details side by side; a Stack puts a red badge on top of the card.">
</p>

### Step 2: the grid, resizing

`col={"sm": 12, "md": 6, "lg": 4}` means: on a small screen a card takes the full width, on a medium screen half, on a large screen a third.

<p align="center">
  <img src="images/lab3-responsive-grid.gif" width="720" alt="Animation: the app window narrows and the grid changes from 3 cards per row to 2, then 1, then widens back to 3.">
</p>

### Step 4: live data, with and without wifi

<p align="center">
  <img src="images/lab3-live-data.gif" width="720" alt="Animation: Suggest a task is clicked, Loading… appears, and a new task from the internet is added. Then the wifi is off, the button is clicked again, and a friendly error message appears instead.">
</p>

#### APIs you can use

Pick one, or use another you like:

| API | What it returns |
| --- | --- |
| [Advice Slip](https://api.adviceslip.com/) | A random piece of advice, one short sentence |
| [Open-Meteo](https://open-meteo.com/en/docs) | Current weather for any latitude and longitude |
| [Dog CEO](https://dog.ceo/dog-api/) | A random dog photo URL |

---

## Make it yours

Pick at least one:

- **A detail screen:** tap a card to open `/task` with everything about that task.
- **An empty state:** a friendly message and an emoji when there are no tasks.
- **Your look:** card colours by priority or category, and a badge that says something only you would say.

---

## Done when

- [ ] Each task is a card built from `Container`, `Row` and `Column`.
- [ ] Narrowing the window changes how many cards fit in a row.
- [ ] The `/add` screen opens, adds a task, and Back returns to the list.
- [ ] The live button shows *"Loading…"*, then a result, and a friendly message when the wifi is off.
- [ ] You added one personal touch and can explain it.
- [ ] You can explain why an `async` handler keeps the app responsive.

---

## Stretch

A **third screen**, or an API result shown in its **own styled card**.

---

## Common snags

<details>
<summary><b>Click to open</b>, when you are stuck</summary>

| Symptom | Likely cause |
| --- | --- |
| Navigation code from the internet doesn't work | Old examples use `page.go()`. Use `page.navigate()`. |
| The Back button does nothing | No `on_view_pop`. |
| The whole app freezes while fetching | `requests` or `time.sleep()` inside a handler. Use `httpx` with `async`/`await`. |
| You see a *coroutine* instead of data | You forgot `await`. |
| *"Loading…"* stays on screen forever | No timeout, so a slow API never finishes. |
| The grid ignores your sizes | A typo in the `col` keys (`sm`, `md`, `lg`). |

</details>

---

## Explore: related Flet Studio projects

- [ResponsiveRow](https://studio.flet.dev/gallery/example/controls/core/responsive_row/responsive_row): `col` values for each screen size. Resize the preview to watch the grid move.
- [Text on image (Stack)](https://studio.flet.dev/gallery/example/controls/core/stack/text_on_image): one control layered on another, the same trick as the priority badge.
- [Building views on route change](https://studio.flet.dev/gallery/example/apps/routing_navigation/building_views_on_route_change): a stack of views with a working Back, the second-screen step.
- [Router featured app](https://studio.flet.dev/gallery/example/apps/router/featured): layout, navigation and several screens in one app. For fast finishers.

---

> **Next, in Lab 4:** close the app and the tasks are gone. Next time, they stay.

[All labs](README.md) · [← Lab 2](lab-02-working-task-list.md) · [Lab 4 →](lab-04-tasks-that-stay.md)
