# BRAVO PLAY tasks

Public hand-off pages, one per design task: https://mrdesign-ww.github.io/bravo-play-tasks/

- One task = one folder `tw-<Teamwork id>/` with `index.html` and `img/`. The folder address is the link that goes to the task.
- The list on the front page is built from `tasks.json` by `tools/build_index.py`.
- Publish with `tools/publish.sh "<message>"`: it rebuilds the list, stops on private data, pushes and waits until the page is live.

Everything here is public. No people's names, e-mails, access keys, player data or internal numbers.
