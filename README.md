# Engineering ramp-up: your workspace

This repository is your workspace for the engineering ramp-up of the **Linguistic Engineering Lab**
(University of Warsaw). The instructions for each week are on the course hub:
<https://speechfoundry.pages.dev/linguistic-engineering-lab/ramp-up/engineering/>.

## Start

1. On GitHub, open this repository, press **Code**, then **Codespaces**, then **Create codespace on main**.
   The first start takes a few minutes. It installs Python's tools and downloads the data.
2. When you see a terminal at the bottom of the window, type `ls` and press Enter. You should see these names, perhaps in another order:

   ```
   README.md  ai-log.md  data  get_data.py  labbook.md  requirements.txt  week1  week2  week3  week4
   ```

3. Next time, open the **same** codespace from <https://github.com/codespaces>. Do not create a new one: a new
   codespace starts from the last saved state on GitHub, not from your unsaved work.

## What is here

| Path | What it is |
| --- | --- |
| `week1/` … `week4/` | One folder for each week of the ramp-up. |
| `data/` | Downloaded by `get_data.py`. Not kept in Git: the data belongs to its sources. |
| `labbook.md` | Your short weekly entry. The course's labs end the same way. |
| `ai-log.md` | Three lines a week about how you used an AI assistant. |
| `.devcontainer/` | The description of your machine. You do not need to touch it. |

## Saving your work

A codespace is a computer that GitHub lends you. It stops after 30 minutes without use and is deleted after
30 days without use. Your work is safe only when it is saved to GitHub. At the end of each session, open
**Source Control** in the left bar, write one line saying what you did, and press **Commit**, then
**Sync Changes**. Week E2 explains what that does.

## AI assistants

The ramp-up runs in **Explain only** mode: an assistant may explain a concept or an error message, but it writes
no code for you. Code suggestions and the chat panel are switched off in this codespace. If you ask an assistant
elsewhere, use the prompt on the week's page, and fill in `ai-log.md`.
