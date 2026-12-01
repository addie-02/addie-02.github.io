---
title: "Teaching"
layout: archive
permalink: /teaching/
---


## Lecture Notes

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
