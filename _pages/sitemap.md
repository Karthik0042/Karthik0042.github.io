---
layout: archive
title: "Sitemap"
permalink: /sitemap/
author_profile: true
description: "Every page on Karthik R's website."
---

<div class="courses-panel" markdown="0">
  <h2 class="courses-panel__heading">Pages</h2>
  <ul class="courses-panel__list">
    {% for link in site.data.navigation.main %}
      <li><a href="{{ link.url | relative_url }}">{{ link.title }}</a></li>
    {% endfor %}
  </ul>
</div>

{% assign stories = site.data.projects | where_exp: "p", "p.page" %}{% if stories.size > 0 %}
<div class="courses-panel" markdown="0">
  <h2 class="courses-panel__heading">Project stories</h2>
  <ul class="courses-panel__list">
    {% for p in stories %}
      <li><a href="{{ p.page | relative_url }}">{{ p.title }}</a></li>
    {% endfor %}
  </ul>
</div>
{% endif %}
{% include academic-courses.html %}
