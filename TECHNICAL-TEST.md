# Technical test: code review

## The task

A colleague has opened a pull request on this repository that adds a basic Profile Pages feature to the Digital Internal Platform. Review the open pull request and answer the 6 questions below to explain what's wrong with it.

You have 20 minutes for all 6 questions. The questions start easy and get harder, so expect to spend less time on the early ones and more on the later ones. Short answers are fine. You won't have time to find everything, and we don't expect you to. Tell us the most important things you notice and why they matter.

## How to do it

- Read the pull request on GitHub. You can also check out the branch locally if you want to. The [project README](digital-internal-platform/README.md) explains how to set it up and run the checks.
- You don't need to fix anything or write any code.
- You can answer the questions in any order. You can talk us through your answers or write notes. Whichever you choose, be ready to explain your reasoning.
- You can ask us questions at any time.

## Questions

File paths are relative to `digital-internal-platform/`.

1. Look at the automated checks listed at the bottom of the pull request page on GitHub. Are they passing or failing? Explain what any one of them is complaining about. Would you merge the pull request as it is?
2. Imagine a user opens the Teams page at `/profiles/teams/`. Look at `profiles/urls.py` and the `ProfileDetailView` in `profiles/views.py`, then tell us what the user would see, why it happens and how you would fix it.
3. Open the `profile_edit` view in `profiles/views.py` and the form it uses in `profiles/forms.py`. Who is allowed to edit a profile, and what could go wrong as a result? Apart from the edit view, what other security problems can you see, and which is the most serious? The templates and `profiles/utils.py` are good places to start.
4. Read the description of the pull request and compare it with the code. Find one claim that isn't true and point to the code that shows it.
5. What should this change have reused from the existing project or from Wagtail? Compare how it builds views and forms with how the search page does it.
6. Imagine you have to leave one review on this pull request. Would you approve it, comment or request changes? What are your top three asks for the author, and what would you leave for later? How would you help the author and the team avoid a pull request like this in future?

## About the project

The project is a small Digital Internal Platform in `digital-internal-platform/`. It has no login or user accounts on the front end, so Profile Pages is simplified for this exercise. All names and data are fictional. Forms are built with [django-crispy-forms](https://pypi.org/project/django-crispy-forms/).
