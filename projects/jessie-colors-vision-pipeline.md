---
layout: project
title: Jessie Colors Sensory-Safe Computer Vision Pipeline
short_title: Jessie Colors Vision
eyebrow: Case 03 / Computer Vision & Computational Geometry
subtitle: Offline Python v5 vectorization combining bilateral edge preservation, 5× facial-attention CIE-LAB quantization, +0.55px outward normal Bezier seam closure, and EDT Pole of Inaccessibility badge placement for Android.
description: Deep-dive case study on Jessie Colors sensory-safe computer vision pipeline, CIE-LAB quantization, Bezier outward normal offset, and Euclidean Distance Transform badge placement.
artifact_type: Production Pipeline (v5)
role: Sole Architect & CV Engineer
visibility: Sanitized Architecture
read_time: 5 min
prev_url: /projects/openjarvis-agent-harness
prev_title: OpenJarvis Agent Harness
next_url: /projects/careerscout-employer-intelligence
next_title: CareerScout ATS Intelligence
repo_url: https://github.com/kayfay/cie-lab-vectorizer
repo_label: cie-lab-vectorizer
---

<div class="key-numbers-strip" id="proof-cv-bezier">
  <div><span class="kn-val">5&times;</span><span class="kn-lbl">Facial-attention CIE-LAB clustering weight</span></div>
  <div><span class="kn-val">+0.55px</span><span class="kn-lbl">Outward normal shift closing AA seams</span></div>
  <div><span class="kn-val">EDT</span><span class="kn-lbl">Pole of Inaccessibility optimal badge anchor</span></div>
  <div><span class="kn-val">Offline</span><span class="kn-lbl">Zero cloud inference needed on Android</span></div>
</div>

<div class="inspection-strip" aria-label="Public inspection and verification artifacts">
  <div><span class="ins-k">Visibility</span><span class="ins-v">Sanitized Core Extracted (<code>cie-lab-vectorizer</code>)</span></div>
  <div><span class="ins-k">Verifiable Proof</span><span class="ins-v">Live Canvas Seam &amp; EDT Demo &middot; ~72 KB Pipeline</span></div>
  <div><span class="ins-k">Inspect</span><span class="ins-v"><a href="https://github.com/kayfay/cie-lab-vectorizer" target="_blank" rel="noopener noreferrer">cie-lab-vectorizer</a> &middot; <a href="#demo-cv">Run Live Demo</a></span></div>
</div>

<figure class="editorial-plate-fig">
  <img src="/assets/img/plate-vision.webp" alt="Minimalist copperplate etching depicting concentric perceptual color rings, drafting compass arcs, and smooth spline curves" class="editorial-plate-img" width="1200" height="675" loading="lazy" decoding="async">
  <figcaption><strong>PLATE III &mdash;</strong> Conceptual optical-geometry plate illustrating perceptual contour quantization &amp; smooth spline fitting. Live Canvas demo below.</figcaption>
</figure>

## Problem &amp; Human-Centered Product Goal
Converting photographs into calm, sensory-safe color-by-number vector canvases for mobile screens fails miserably with naive RGB k-means and raw polygon tracing:
- **Expression Loss:** Global quantization crushes subtle skin tones and eye regions, turning portraits grotesque or unrecognizable.
- **Anti-Aliasing Hairline Cracks:** Adjacent vector polygons drawn mathematically edge-to-edge leave faint sub-pixel white gaps under Android Skia anti-aliasing.
- **Unreadable Region Labels:** Placing region numbers at naive polygon centroids puts labels *outside* concave crescents or directly on narrow borders.

## Mathematical Formulation (HTML5 MathML)
<div class="formula-box">
  <math display="block" aria-label="Outward normal offset P prime equals P plus 0.55 times unit normal vector n; weighted perceptual color distance delta E with 5x facial attention factor">
    <mrow>
      <msup><mi mathvariant="bold">P</mi><mo>&prime;</mo></msup>
      <mo>=</mo>
      <mi mathvariant="bold">P</mi>
      <mo>+</mo>
      <mn>0.55</mn><mspace width="0.2em"/><mover><mi mathvariant="bold">n</mi><mo>^</mo></mover>
      <mspace width="2.2em"/>
      <mi>d</mi><mo>(</mo><mi>i</mi><mo>,</mo><mi>k</mi><mo>)</mo>
      <mo>=</mo>
      <msub><mi>w</mi><mi>i</mi></msub>
      <mo>&sdot;</mo>
      <msqrt>
        <msup><mrow><mo>(</mo><mi>&Delta;</mi><msup><mi>L</mi><mo>*</mo></msup><mo>)</mo></mrow><mn>2</mn></msup>
        <mo>+</mo>
        <msup><mrow><mo>(</mo><mi>&Delta;</mi><msup><mi>a</mi><mo>*</mo></msup><mo>)</mo></mrow><mn>2</mn></msup>
        <mo>+</mo>
        <msup><mrow><mo>(</mo><mi>&Delta;</mi><msup><mi>b</mi><mo>*</mo></msup><mo>)</mo></mrow><mn>2</mn></msup>
      </msqrt>
    </mrow>
  </math>
  <span class="formula-note">Where <em>w<sub>i</sub></em> = 5.0 inside detected facial-attention masks and 1.0 elsewhere, ensuring palette budget preserves human expression before background detail.</span>
</div>

## Interactive Proof Micro-Demo: CIE-LAB + Bezier Seam &amp; EDT Visualizer
<div class="demo-panel" id="demo-jessie" data-demo="jessie">
  <div class="demo-header">
    <div>
      <span class="chapter-eyebrow">Live Canvas Computational Geometry Micro-Demo</span>
      <h3 style="margin:0;">Toggle +0.55px Outward Normal Shift &amp; EDT Pole Placement</h3>
    </div>
    <span class="demo-badge">Pure JS / HiDPI Canvas</span>
  </div>

  <div class="demo-presets" role="group" aria-label="Geometry toggles">
    <button type="button" class="demo-preset-btn is-active" data-cv-toggle="seam">Outward Shift: +0.55px (ON)</button>
    <button type="button" class="demo-preset-btn is-active" data-cv-toggle="edt">Badge Anchor: EDT Pole</button>
    <button type="button" class="demo-preset-btn" data-cv-toggle="raw">Show Naive Centroid &amp; Seams</button>
  </div>

  <div class="demo-grid demo-grid--cv">
    <canvas id="canvas-jessie-cv" width="460" height="230" aria-label="Interactive geometric comparison contrasting anti-aliased polygon seams and centroid misplacement against +0.55px outward normal closure and EDT Pole of Inaccessibility"></canvas>
    <div class="demo-readout">
      <div class="readout-row"><span>Boundary Seam Status</span><output id="cv-seam-out" class="gate-ok">CLOSED (+0.55px)</output></div>
      <div class="readout-row"><span>Label Placement</span><output id="cv-edt-out">EDT MAX-INSCRIBED</output></div>
      <div class="readout-row"><span>Perceptual Space</span><output>CIE-LAB (5&times; Face)</output></div>
      <div class="readout-row"><span>Renderer Target</span><output>Android Vector (Offline)</output></div>
    </div>
  </div>
  <noscript><p>Static fallback: Shifting closed Bezier control points outward by +0.55px along surface normals eliminates sub-pixel white fill seams, while EDT locates the maximum-inscribed interior circle center for concave region badges.</p></noscript>
</div>

## Pipeline Anatomy &amp; Iteration History (v1 &rarr; v5)
1. **Bilateral Edge-Preserving Filter:** Smooths photographic sensor noise without blurring high-contrast semantic edges.
2. **CIE-LAB + 5&times; Facial-Attention Quantization:** Allocates more perceptual color clusters to eyes, skin, and expression features than uniform background texture.
3. **Connected Components &amp; Tiny-Speck Pruning:** Merges sub-threshold micro-regions to preserve sensory-safe simplicity for mobile touch tapping.
4. **Closed Bezier Spline Fit (+0.55px Normal Offset):** Produces silky scalable vector contours with zero Skia anti-alias cracks.
5. **EDT Pole of Inaccessibility:** Places each region's number badge at the point furthest from any edge boundary.

## Engineering Trade-Offs &amp; Key Terms

| Term / Decision | Chosen Approach | Rejected Alternative | Why It Won |
| :--- | :--- | :--- | :--- |
| Color Space | **CIE-LAB** (perceptually uniform) | Standard sRGB Euclidean | Matches human perceived color difference (&Delta;E) |
| Seam Strategy | `+0.55px` outward normal overlap | Thicker opaque stroke overlay | Keeps crisp delicate linework without hiding fine regions |
| Badge Anchor | **Euclidean Distance Transform (EDT)** | Geometric polygon centroid | Never places labels outside concave/crescent shapes |
| Execution Mode | Offline Python v5 vectorizer | Real-time cloud CV API | Zero ongoing inference bill, instant native Android load |
