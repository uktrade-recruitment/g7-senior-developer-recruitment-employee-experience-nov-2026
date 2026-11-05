# Technical test: code review

## The task

A colleague has opened a pull request on this repository that adds a basic People Finder to the intranet prototype. Review the open pull request and answer the 7 questions below to explain what's wrong with it.

You have 20 minutes for all 7 questions. The questions start easy and get harder, so expect to spend less time on the early ones and more on the later ones. Short answers are fine. You won't have time to find everything, and we don't expect you to. Tell us the most important things you notice and why they matter.

## How to do it

- Read the pull request on GitHub. You can also check out the branch locally if you want to. The [project README](wagtail-intranet-site/README.md) explains how to set it up and run the checks.
- You don't need to fix anything or write any code.
- You can answer the questions in any order. You can talk us through your answers or write notes. Whichever you choose, be ready to explain your reasoning.
- You can ask us questions at any time.

## Questions

File paths are relative to `wagtail-intranet-site/`.

Question 1. Look at the automated checks listed at the bottom of the pull request page on GitHub. Are they passing or failing, what is one of them complaining about, and would you merge the pull request as it is?

Question 2. Open the `person_edit` view in `people/views.py` and the form it uses in `people/forms.py`. Who is allowed to edit a profile, which fields can they change, and what could go wrong as a result?

Question 3. Imagine a user opens the Teams page at `/people/teams/`. Look at `people/urls.py` and the `PersonDetailView` in `people/views.py`, then tell us what the user would see, why it happens and how you would fix it.

Question 4. Read the description of the pull request and compare it with the code. Find one claim that isn't true and point to the code that shows it.

Question 5. Apart from the edit view, what security problems can you see? The templates and `people/utils.py` are good places to start. Which problem is the most serious?

Question 6. The project requires 100% test coverage. Do the tests in this pull request show that the feature works? Give an example.

Question 7. What should this change have reused from the existing project or from Wagtail? Compare how it builds views and forms with how the search page does it.

## About the project

The project is a small Wagtail (Django) intranet prototype in `wagtail-intranet-site/`. It has no login or user accounts on the front end, so the People Finder is simplified for this exercise. All names and data are fictional. Forms are built with [django-crispy-forms](https://pypi.org/project/django-crispy-forms/).
