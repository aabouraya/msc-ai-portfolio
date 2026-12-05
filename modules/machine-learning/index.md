---
title: Machine Learning
module: machine-learning
nav_order: 0
short_title: Overview
permalink: /modules/machine-learning/
summary: >-
  Applying and critically appraising machine learning techniques to real-world
  problems, including dataset suitability and the professional and ethical
  issues facing ML practitioners.
---
{%- assign mod = site.data.modules | where: "slug", "machine-learning" | first -%}

<ul class="cards">
  <li class="card">
    <h3><a href="formative-activities/">Formative activities</a></h3>
    <p>Correlation and regression experiments; Jaccard distance.</p>
  </li>
  <li class="card">
    <h3><a href="discussions/">Discussions</a></h3>
    <p>Lessons from the forums.</p>
  </li>
</ul>

## Learning outcomes

{% for outcome in mod.outcomes %}
**LO{{ forloop.index }}.** {{ outcome }}
{% endfor %}

## Required e-Portfolio artefacts

| Artefact | Evidences |
| --- | --- |
| Collaborative discussion forum summaries | LO1, LO2 |
| Outcomes from the team exercises | LO1–LO4 |
| Reflective piece *(strict word limit)* | LO1–LO4 |
| Summary of learning outcomes | – |
| Team meeting notes | LO4 |
| Feedback from peers and tutors | – |
| Professional skills matrix and action plan (PDP) | – |
| Other artefacts, mapped to the learning outcomes | varies |

## Artefact index

| Artefact | Evidences |
| --- | --- |
| [Unit 3: correlation and regression experiments](formative-activities/#1-correlation-and-regression-unit-3) | LO1, LO2 |
| [Jaccard distance calculations](formative-activities/#2-jaccard-distance) | LO1, LO2 |
| [Collaborative discussion 1: Industry 4.0 to 5.0](discussions/#discussion-1--from-industry-40-to-industry-50) | LO1, LO2 |

## Skills targeted in this module

{% for skill in mod.skills %}- {{ skill }}
{% endfor %}

<div class="ack">
  <p class="ack-title">AI Acknowledgement</p>
  <p>This e-portfolio and all linked artifact pages were proofread, refined, and
  formatted with the assistance of Grammarly and Claude. All analyses,
  interpretations, conclusions, and recommendations represent my own independent
  work.</p>
</div>
