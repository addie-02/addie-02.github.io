---
title: "Teaching"
layout: archive
permalink: /teaching/
---


## Lecture Notes

A course of lecture notes that starts at first-year calculus and builds towards mathematical biology research. New lessons are added as they are written.

**How to use these notes**

- Each lesson opens with a motivating example from mathematical biology, then states its results in numbered boxes, each with a short intuition.
- Proofs, worked solutions and Python code sit in collapsible dropdowns, so you can try things yourself first.
- Every lesson ends with a few exercises; links at the bottom of each page take you to the previous and next lesson, and the sidebar lists them all.
- Lessons print cleanly (or save as PDF from the print dialogue), with all dropdowns expanded.

{% comment %} Sorting by chapter_order first makes group_by keep chapters in that order
   (sorting by name would put "10. ..." before "2. ..."). {% endcomment %}
{% assign chapters = site.lessons | sort: "chapter_order" | group_by: "chapter" %}
{% for chapter in chapters %}
  {% assign sorted_lessons = chapter.items | sort: "lesson_order" %}
  <details class="dropdown-box">
    <summary>{{ chapter.name }}</summary>
    <ul>
      {% for lesson in sorted_lessons %}
        <li><a href="{{ lesson.url | relative_url }}">{{ lesson.title }}</a>{% if lesson.excerpt %} — {{ lesson.excerpt }}{% endif %}</li>
      {% endfor %}
    </ul>
  </details>
{% endfor %}
