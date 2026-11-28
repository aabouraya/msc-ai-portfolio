---
layout: default
title: Home
---
{%- comment -%}
  Module cards come from _data/modules.yml. Started modules get a card with a
  link; not-started modules have no published pages yet, so they are listed
  without links.
{%- endcomment -%}
{%- assign started = site.data.modules | where_exp: "m", "m.status != 'not-started'" -%}
{%- assign upcoming = site.data.modules | where: "status", "not-started" -%}

<section class="hero hero--home">
  <p class="eyebrow">{{ site.institution }} · {{ site.programme }}</p>
  <h1>MSc Artificial Intelligence e-Portfolio</h1>
  <p class="subtitle">{{ site.author }}</p>
  <p class="hero-intro">
    Evidence of my learning in each module: the work I produced, mapped to the
    module's learning outcomes, and what I took from it.
  </p>
</section>

<h2 class="section-title">Modules</h2>

<ul class="cards cards--modules">
  {%- for mod in started %}
  {%- assign url = '/modules/' | append: mod.slug | append: '/' | relative_url %}
  <li class="card card--module card--{{ mod.status }}">
    <p class="meta">
      <span class="badge badge--{{ mod.status }}">{{ mod.status | replace: '-', ' ' }}</span>
      <span class="muted">{{ mod.term }}</span>
    </p>
    <h3><a href="{{ url }}">{{ mod.title }}</a></h3>
    <p class="card-summary">{{ mod.summary }}</p>
    <p class="card-link"><a href="{{ url }}" aria-label="Open the {{ mod.title }} e-portfolio">Open e-portfolio →</a></p>
  </li>
  {%- endfor %}
</ul>

{%- if upcoming.size > 0 %}
<p class="upcoming muted">
  <strong>Coming next:</strong>
  {% for mod in upcoming %}{{ mod.title }}{% unless forloop.last %} · {% endunless %}{% endfor %}
</p>
{%- endif %}
