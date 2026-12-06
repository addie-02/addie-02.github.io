---
title: "Research"
layout: archive
permalink: /research/
---

## Projects
---
<div class="project-entry">
  <div class="project-media">
    <picture>
      <source srcset="{{ site.baseurl }}/images/projects/bee_abm_animation_orchard.webp" type="image/webp">
      <img src="{{ site.baseurl }}/images/projects/bee_abm_animation_orchard.gif" alt="Bee ABM simulation output" width="900" height="900" loading="lazy" decoding="async">
    </picture>
  </div>
  <div class="project-text">
    <h3>Bee Foraging Agent-Based Model (WIP)</h3>
    <p>An on-lattice agent-based model of bee foraging behaviour, incorporating flower pollination dynamics, waggle-dance-style recruitment, and Q-learning for adaptive foraging strategy. Implemented in Python.</p>
    <p><a class="project-link" href="https://github.com/addie-02/bee-foraging-abm" target="_blank" rel="noopener">View repository →</a></p>
  </div>
</div>

<div class="project-entry">
  <div class="project-media">
    <img src="{{ site.baseurl }}/images/projects/predictions.gif" alt="FDA electricity demand forecast" width="1500" height="600" loading="lazy" decoding="async">
  </div>
  <div class="project-text">
    <h3>National Grid: Function-on-Function Electricity Demand Forecasting (WIP)</h3>
    <p>SAMBa ITT24 project modelling UK electricity demand via function-on-function regression (<code>pffr()</code>, R), with functional covariates for lagged demand, temperature, wind speed, and activity profiles across five UK cities. Post-modelling analysis included FPCA and covariance surface visualisation.</p>
    <p><a class="project-link" href="https://github.com/addie-02/ITT24-FDA-NGED" target="_blank" rel="noopener">View repository →</a></p>
  </div>
</div>

<div class="project-entry">
  <div class="project-media">
    <img src="{{ site.baseurl }}/images/projects/placeholder.svg" alt="Figure coming soon" loading="lazy">
  </div>
  <div class="project-text">
    <h3>Adaptive Therapy: Resistance Formation Modelling</h3>
    <p>Extension of a Lotka-Volterra competition model (Gallagher et al., 2025) with a drug-concentration-dependent resistance formation function λ(D; c), PK drug decay, and bactericidal death rates, comparing constant, adaptive, and threshold dosing regimes.</p>
    <!-- Add a "View repository →" link here (as in the projects above) once the code is public. -->
  </div>
</div>

## Papers
---

{% for pub in site.publications reversed %}
  <div class="paper-entry">
    <h3>{{ pub.title }}</h3>
    <p><em>{{ pub.venue }}</em>, {{ pub.date | date: "%Y" }}</p>
    <p>{{ pub.excerpt }}</p>
    {% if pub.paperurl %}<p><a href="{{ pub.paperurl }}" target="_blank" rel="noopener">Full paper →</a></p>{% endif %}
  </div>
{% endfor %}

{% if site.publications.size == 0 %}
  <p><em>No papers published yet — check back soon!</em></p>
{% endif %}
