---
layout: default
title: Book Log
permalink: /reading-log/
---

On this page, you'll find my highly subjective thoughts on books. If you want to know about new reviews, subscribe to the [RSS feed](/feed/books.xml).

<div class="book-log">
  {% for book in site.data.books %}
  {% assign anchor = book.title | append: '-' | append: book.date | slugify %}
  <div class="book-entry" id="{{ anchor }}">
    <slant>
      <blog-date>
        <div><code>{{ book.date | date: "%b %Y" }}</code></div>
      </blog-date>
    </slant>
    <article class="book-card">
      <div class="book-meta">
        {% if book.cover and book.cover != "none" %}
        <img class="book-cover" src="https://covers.openlibrary.org/b/id/{{ book.cover }}-M.jpg" alt="Cover of {{ book.title }}" loading="lazy">
        {% else %}
        <div class="book-cover book-cover-missing" aria-hidden="true">{{ book.title }}</div>
        {% endif %}
        <div class="book-title">{{ book.title }}</div>
        <div class="book-author">{{ book.author }}</div>
      </div>
      <div class="book-notes">{{ book.notes | markdownify }}</div>
    </article>
  </div>
  {% endfor %}
</div>
