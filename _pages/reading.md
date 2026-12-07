---
layout: default
title: Book Log
permalink: /reading-log/
---

On this page, you'll find my highly subjective thoughts on books. If you want to know about new reviews, subscribe to the [RSS feed](/feed/books.xml).

<div id="reading-log"></div>

<table>
  <thead>
    <tr>
      <th>Title</th>
      <th>Author</th>
      <th>Date</th>
      <th>Notes</th>
    </tr>
  </thead>
  <tbody>
    {% for book in site.data.books %}
    {% assign anchor = book.title | append: '-' | append: book.date | slugify %}
    <tr id="{{ anchor }}">
      <td><a href="#{{ anchor }}"></a><b>{{ book.title }}</b></td>
      <td>{{ book.author }}</td>
      <td>{{ book.date | date: "%b %Y"}}</td>
      <td>{{ book.notes | markdownify }}</td>
    </tr>
    {% endfor %}
  </tbody>
</table>