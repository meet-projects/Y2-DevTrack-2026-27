# Lab 4 · Databases & Deployment: tasks that stay

[All labs](README.md) · [← Lab 3](lab-03-real-app-layout.md) · **Lab 4**

> **Goal:** your tasks live in a Supabase table, so they survive closing the app. Your keys stay out of GitHub, and Row Level Security is on with a policy you can explain.

> **Start from:** your Lab 3 code. **Before** the session you need a Supabase account, and:
>
> ```bash
> pip install supabase python-dotenv
> ```

<p align="center">
  <img src="images/lab4-tasks-stay.gif" width="720" alt="Animation: the app shows three tasks, the app is closed while the Supabase table still holds them, then the app reopens, loads from Supabase, and shows the same three tasks.">
</p>

---

## Steps

| # | Step | What you do |
| :-: | --- | --- |
| 1 | **Design the table** | In the Supabase **Table Editor**, create a `tasks` table whose columns match your `Task` dataclass: an `id` primary key, `title`, `done` (default `false`), `priority` (default `1`) and your own field. Add two rows by hand. |
| 2 | **Keep secrets out** | Put the project URL and the **anon** key in `.env`, add `.env` to `.gitignore`, and load them with `load_dotenv()`. Check that `git status` does **not** list `.env`. |
| 3 | **Load and save** | At startup, select the rows and turn them into objects with `[Task(**row) for row in rows]`. Write to the table on every add (`insert`), tick (`update`) and delete (`delete`), using the task's `id`. |
| 4 | **Turn on RLS** | Enable **Row Level Security** and watch the app get `[]`. Add a policy that lets the app read and write tasks. |
| 5 | **Make it yours** | Add at least one personal touch (ideas below). |

### Steps 1 and 3: the table matches the dataclass

<p align="center">
  <img src="images/lab4-table-matches-task.png" width="720" alt="A Task dataclass with fields id, title, done, priority and category next to a Supabase tasks table with the same columns, colour-matched. [Task(**row) for row in rows] turns each row into an object.">
</p>

### Step 2: keys stay on your laptop

<p align="center">
  <img src="images/lab4-keep-secrets-out.png" width="720" alt="main.py and .gitignore go from your laptop to the GitHub repo. .env, holding the URL and anon key, is blocked by .gitignore and never reaches GitHub.">
</p>

> **Keys never go in chats, slides or GitHub.** They live only in your `.env` file.

---

## Make it yours

Pick at least one:

- **Your own column:** a category or due day that is saved in the table and shown on the card.
- **Clear done:** a button that deletes every finished task from the table.
- **Sorted:** load the tasks in priority order with `.order()`.
- **A live count:** *"7 tasks saved"*, counted from the table, not the screen.

---

## Done when

- [ ] The `tasks` table has columns matching `Task` and a primary key.
- [ ] Tasks are still there after closing and reopening the app.
- [ ] Adding, ticking and deleting each show up in the Table Editor.
- [ ] `.env` is **not** in the GitHub repo.
- [ ] RLS is on, with a policy you can explain.
- [ ] You added one personal touch and can explain it.

---

## Research

List the tables behind an app you use every day.

## Stretch

Deploy with `flet publish` and GitHub Pages, and share the link.

---

## Common snags

<details>
<summary><b>Click to open</b>, when you are stuck</summary>

| Symptom | Likely cause |
| --- | --- |
| A key is on GitHub | You committed `.env`. **Make a new key in Supabase straight away.** |
| The app has more power than it should | You used the **service-role** key instead of the **anon** key. |
| Every select quietly returns `[]` | RLS is on with no policy. |
| `Task(**row)` fails | The table has a column the dataclass lacks, such as `created_at`. Select only the columns `Task` has. |
| A change is gone the next day | You changed the object but not the table. |
| Update and delete hit nothing | Your `Task` has no `id`. |

</details>

---

## Explore: related Flet Studio projects

- [CRUD "User Manager"](https://studio.flet.dev/gallery/example/cookbook/declarative_vs_imperative_crud_app/declarative): add, edit and delete records on one screen. It does the same four operations as this lab but keeps them in a list. Where would each Supabase call go?
- [Shared preferences](https://studio.flet.dev/gallery/example/services/shared_preferences/shared_preferences): saves data on the device itself. Compare: data on one device versus a database any device can reach.
- [Auth page redirect](https://studio.flet.dev/gallery/example/apps/router/auth_page): a login page that guards the other screens.

---

> **Next, in Session 5:** ship it, with a live link anyone can open.

[All labs](README.md) · [← Lab 3](lab-03-real-app-layout.md)
