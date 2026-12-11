PAGES = [
    ("index.html", "Overview", "Project Overview",
     [("highlights", "Summary and Highlights"), ("contents", "Take a Closer Look"), ("files", "Project Files")]),
    ("design.html", "Requirements and Trade Studies", "Requirements and Trade Studies",
     [("requirements", "Design Requirements"), ("trade-studies", "Trade Studies"), ("substrate-change", "Substrate Change")]),
    ("architecture.html", "Architecture and Simulation", "Architecture and Simulation",
     [("hand-calculations", "Hand Calculations"), ("validation", "Staged Validation"), ("squint", "Beam Squint Correction"), ("final-simulation", "Final Design Simulation")]),
    ("antenna.html", "Antenna", "Antenna Design",
     [("architecture", "Layout"), ("dimensions", "Dimensions"), ("drawings", "Drawings"), ("files", "Files")]),
    ("base.html", "Enclosure", "Enclosure Design",
     [("assembly", "Assembly"), ("details", "Base"), ("clamp", "Connector Clamp"), ("cover", "Cover"), ("drawings", "Drawings"), ("gdt", "GD&amp;T"), ("files", "Files")]),
    ("testing.html", "Testing", "Testing",
     [("plan", "Test Plan"), ("setup", "Test Setup"), ("results", "Results"), ("gain", "Realized Gain"), ("band", "Band Response"), ("comparison", "Comparison"), ("open", "Still Open")]),
    ("manufacturing.html", "Manufacturing", "Manufacturing, Parts and Cost",
     [("pcb", "PCB Fabrication"), ("printing", "Printed Parts"), ("assembly", "Assembly"), ("parts", "Parts List"), ("cost", "Cost")]),
    ("next.html", "Next Steps", "Next Steps",
     [("radome", "Radome"), ("body", "On-Body Performance"), ("radio", "Full Radio System"), ("packaging", "Packaging")]),
]


def hero(report_section, title, desc):
    return f"""<section class="hero"><div class="in">
<p class="eyebrow">Report section: {report_section}</p>
<h1>{title}</h1>
<p class="lead">{desc}</p>
</div></section>"""


TEX_SRC = [
    r"\lambda_g = \frac{c}{f\sqrt{\varepsilon_{\mathrm{eff}}}} = \frac{3\times10^{8}\ \mathrm{m/s}}{\left(24\times10^{9}\ \mathrm{Hz}\right)\sqrt{2.8}} \approx 7.5\ \mathrm{mm}, \qquad \frac{\lambda_g}{2} \approx 3.7\ \mathrm{mm}",
    r"P_{\mathrm{rx}} = P_{\mathrm{tx}} - L_{\mathrm{A}} + G_{\mathrm{horn}} - L_{\mathrm{fs}} + G - L_{\mathrm{B}}",
    r"-72 = -10 - 10 + 20 - 70 + G - 10 \quad\Rightarrow\quad G \approx 8\ \mathrm{dBi}",
    r"L_{\mathrm{fs}} = 20\log_{10}\!\left(\frac{4\pi d}{\lambda_0}\right) = 20\log_{10}\!\left(\frac{4\pi\,(3\ \mathrm{m})}{0.0125\ \mathrm{m}}\right) \approx 70\ \mathrm{dB}",
    r"W = \frac{c}{2f}\sqrt{\frac{2}{\varepsilon_r + 1}}",
    r"\varepsilon_{\mathrm{eff}} = \frac{\varepsilon_r + 1}{2} + \frac{\varepsilon_r - 1}{2}\left(1 + 12\,\frac{h}{W}\right)^{-1/2}",
    r"\Delta L = 0.412\,h\,\frac{\left(\varepsilon_{\mathrm{eff}} + 0.3\right)\left(\frac{W}{h} + 0.264\right)}{\left(\varepsilon_{\mathrm{eff}} - 0.258\right)\left(\frac{W}{h} + 0.8\right)}",
    r"L = \frac{c}{2f\sqrt{\varepsilon_{\mathrm{eff}}}} - 2\,\Delta L",
    r"\lambda_0 = \frac{c}{f} = 12.5\ \mathrm{mm}, \qquad d = 0.8\,\lambda_0 = 10\ \mathrm{mm}",
]
import json as _j, subprocess as _sp, os as _os
_out = _sp.run(["node", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "tex.js")], input=_j.dumps(TEX_SRC), capture_output=True, text=True, check=True).stdout
TEX = [f'<div class="tex">{h}</div>' for h in _j.loads(_out)]

BODIES = {}

# =========================================================== OVERVIEW
BODIES["index"] = lambda fig, table, todo, MET, OPEN: f"""
<section class="home-hero"><div class="in">
<h1>24 GHz Wearable Patch Antenna</h1>
<p class="lead">Group 4: Menachem Grossbaum, Kenneth Vazquez, Diandre Smith, John Santana, Xavier Brown, Babacar Sarr</p>
</div>
<img src="img/hero.jpg" alt="Assembled antenna unit with the cover closed and the 2.92 mm cable attached">
</section>

<section class="hl" id="highlights">
<div class="wide"><h2>Summary and Highlights</h2></div>
<div class="track" id="track">
<div class="card"><p>2&times;2 patch array on 0.508 mm Rogers RO4350B, fed through a solderless 2.92 mm edge-launch connector.</p><div class="media"><img src="img/antenna-hero.jpg" alt="Antenna board with connector"></div></div>
<div class="card"><p>Simulated in HFSS.</p><div class="media stats"><div><b>&minus;26 dB</b><span>Return loss at 24 GHz</span></div><div><b>800 MHz</b><span>&minus;10 dB bandwidth</span></div><div><b>11.54 dBi</b><span>Peak realized gain</span></div></div></div>
<div class="card"><p>Tested at General Dynamics.</p><div class="media stats"><div><b>24.000 GHz</b><span>Signal received</span></div><div><b>8&ndash;10 dBi</b><span>Estimated realized gain</span></div><div><b>1 GHz</b><span>Band response</span></div></div></div>
<div class="card"><p>PLA base with heat-set inserts and a connector clamp, and a snap-fit ABS cover that acts as a radome.</p><div class="media"><video src="img/assembly.mp4" poster="img/assembly-poster.jpg" autoplay muted loop playsinline aria-label="Assembly sequence"></video></div></div>
<div class="card"><p>Total prototype cost of $578 against a $1,000 budget.</p><div class="media"><img class="photo" src="img/product-cut.png" alt="Final prototype: antenna in the base with the connector and cable"></div></div>
</div>
<div class="dots" id="dots"></div>
</section>

<section class="closer" id="contents"><div class="wide">
<h2>Take a closer look.</h2>
<div class="panel nostage">
<ul class="picks" id="picks">
<li><a href="design.html" data-img="0"><span class="lbl"><span class="num">1</span>Requirements and Trade Studies</span><svg class="go" viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 14h10M15 10l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
<li><a href="architecture.html" data-img="1"><span class="lbl"><span class="num">2</span>Architecture and Simulation</span><svg class="go" viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 14h10M15 10l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
<li><a href="antenna.html" data-img="2"><span class="lbl"><span class="num">3</span>Antenna Design</span><svg class="go" viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 14h10M15 10l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
<li><a href="base.html" data-img="3"><span class="lbl"><span class="num">4</span>Enclosure Design</span><svg class="go" viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 14h10M15 10l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
<li><a href="testing.html" data-img="4"><span class="lbl"><span class="num">5</span>Testing</span><svg class="go" viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 14h10M15 10l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
<li><a href="manufacturing.html" data-img="5"><span class="lbl"><span class="num">6</span>Manufacturing, Parts and Cost</span><svg class="go" viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 14h10M15 10l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
<li><a href="next.html" data-img="6"><span class="lbl"><span class="num">7</span>Next Steps</span><svg class="go" viewBox="0 0 28 28" width="28" height="28" aria-hidden="true"><circle cx="14" cy="14" r="13" fill="none" stroke="currentColor" stroke-width="1.5"/><path d="M9 14h10M15 10l4 4-4 4" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>
</ul>

</div>
</div></section>

<section class="band alt" id="files"><div class="wide">
<h2>Project Files</h2>
<div class="dl">
<a href="files/enclosure-assembly-step.zip" download><strong>Full assembly, 3D model (STEP)</strong><span>Base, cover, antenna, connector, fasteners &middot; 1.3 MB zip</span></a>
<a href="files/antenna.step" download><strong>Antenna board, 3D model (STEP)</strong><span>140 KB</span></a>
<a href="img/base-drawing-clean.png" target="_blank" rel="noopener"><strong>Enclosure base drawing</strong><span>Sheet 1 of 2</span></a>
<a href="img/lid-drawing-clean.png" target="_blank" rel="noopener"><strong>Enclosure lid drawing</strong><span>Sheet 2 of 2</span></a>
<a href="files/antenna-gerbers.zip" download><strong>Antenna Gerber and drill files</strong><span>2 KB zip</span></a>
<a href="files/antenna-kicad.zip" download><strong>Antenna KiCad project</strong><span>2 KB zip</span></a>
<a href="files/antenna-hfss.zip" download><strong>HFSS project</strong><span>RO4350B_2x2_Final.aedt &middot; 72 KB zip</span></a>
<a href="files/FinalReport_Group4_RFAntenna.pdf" target="_blank" rel="noopener"><strong>Final report (PDF)</strong><span>20 pages &middot; 0.8 MB</span></a>
</div>
</div></section>

<script>
(function(){{
  var track=document.getElementById('track'),dots=document.getElementById('dots');
  var cards=[].slice.call(track.children);
  cards.forEach(function(c,i){{var b=document.createElement('button');b.setAttribute('aria-label','Highlight '+(i+1));
    b.onclick=function(){{track.scrollTo({{left:c.offsetLeft-cards[0].offsetLeft,behavior:'smooth'}});}};dots.appendChild(b);}});
  function upd(){{var x=track.scrollLeft,best=0,d=1e9;cards.forEach(function(c,i){{var dd=Math.abs(c.offsetLeft-cards[0].offsetLeft-x);if(dd<d){{d=dd;best=i;}}}});
    [].forEach.call(dots.children,function(b,i){{b.className=i===best?'on':'';}});}}
  track.addEventListener('scroll',function(){{window.requestAnimationFrame(upd);}});upd();
}})();
</script>
"""

# =========================================================== DESIGN
REQ = [
    ("R-01", "Shall", "Operate at 24 GHz center frequency", "Assigned operating frequency"),
    ("R-02", "Shall", "Minimum gain of 8 dBi under real-world conditions", "Good performance after accounting for real-world losses"),
    ("R-03", "Shall", "Return loss (S11) better than &minus;10 dB at 24 GHz", "Good impedance match"),
    ("R-04", "Shall", "Substrate dielectric constant (&epsilon;<sub>r</sub>) &lt; 3.5", "Keeps patch and feed geometries manufacturable at 24 GHz"),
    ("R-05", "Shall", "Strain relief on the feed connection", "Prevents cable tugs from damaging the PCB"),
    ("R-06", "Shall", "Prototype budget &le; $1,000", "Senior design budget"),
    ("R-07", "Shall", "&minus;10 dB bandwidth of at least 500 MHz around 24 GHz", "Usable data bandwidth; leaves margin for fabrication shift"),
    ("R-08", "Should", "Simulated gain of 11&ndash;12 dBi", "Predicted 3&ndash;4 dB buffer above R-02 for real-world losses"),
    ("R-09", "Should", "Lose &le; 3 dB of gain when worn on the body", "Reasonable on-body degradation"),
    ("R-10", "May", "Real-world gain &ge; 10 dBi across the R-07 bandwidth", "Ideal four-element performance"),
]

BODIES["design"] = lambda fig, table, todo, MET, OPEN: f"""
{hero("Problem Description; Trade Studies", "Requirements and Trade Studies", "The design requirements and the complete scoring matrices for the three trade studies summarized in the report.")}

<section class="band" id="requirements"><div class="in">
<h2>Design Requirements</h2>
<p class="copy">Requirements are ranked Shall (mandatory), Should (desired) and May (ideal). R-01, R-02, R-03, R-07 and R-08 drove the substrate, array size and feed design. Verification of each requirement is on the <a href="testing.html#results">Testing</a> page.</p>
{table(["ID", "Priority", "Requirement", "Rationale"], [[f"<b>{a}</b>", b, c, d] for a, b, c, d in REQ])}
</div></section>

<section class="band alt" id="trade-studies"><div class="in">
<h2>Trade Studies</h2>
<p class="copy">Each study compared four options against weighted criteria derived from the requirements. All six team members scored each option from 1 to 3 independently; the tables show the averages.</p>

<h3 id="trade-study-1">Trade Study 1: Substrate</h3>
{table(["Option", "Description"], [
    ("sel", ["<b>A. Rogers RT/5880, rigid</b> <span class=badge>Selected</span>", "Low-loss laminate, &epsilon;<sub>r</sub> = 2.2, tan&delta; = 0.0009"]),
    ["B. Kapton flexible PCB", "Polyimide film, &epsilon;<sub>r</sub> = 3.5, tan&delta; = 0.003"],
    ["C. LCP flexible PCB", "Liquid crystal polymer, &epsilon;<sub>r</sub> = 2.9, tan&delta; = 0.002"],
    ["D. Rogers tile hybrid", "Rigid Rogers tiles joined by flexible Kapton interconnects"],
])}
{table(["Criterion (weight)", "A", "B", "C", "D"], [
    ["Gain / RF performance (25%)", "2.83", "2.17", "2.83", "2.83"],
    ["Ease of fabrication (20%)", "2.33", "2.33", "1.67", "1.67"],
    ["Cost and material availability (20%)", "2.33", "2.33", "1.00", "2.17"],
    ["Durability (15%)", "2.67", "1.83", "2.50", "2.33"],
    ["Flexibility / conformability (15%)", "1.50", "2.67", "2.83", "2.33"],
    ["Design innovation (5%)", "1.50", "2.00", "2.33", "2.83"],
    ("pick", ["Weighted average", "2.34", "2.25", "2.16", "2.32"]),
], num=(1, 2, 3, 4))}
<p class="copy">The rigid Rogers board scored highest on RF performance, fabrication and availability. Its low flexibility score was accepted because a 2&times;2 array at 24 GHz is small enough to stay rigid while the enclosure provides the wearable interface.</p>

<h3 id="trade-study-2">Trade Study 2: Array and Feed Configuration</h3>
{table(["Option", "Description"], [
    ["A. 1&times;4 series", "Four patches in a line, series-fed"],
    ["B. 2&times;4 hybrid", "Two rows of four, center-fed with series columns"],
    ("sel", ["<b>C. 2&times;2 hybrid</b> <span class=badge>Selected</span>", "Two columns of two, center-fed at a T-junction, each column series-fed"]),
    ["D. 2&times;2 corporate", "Each patch fed through its own branch of a power divider"],
])}
{table(["Criterion (weight)", "A", "B", "C", "D"], [
    ["Horizontal coverage (30%)", "1", "3", "2", "2"],
    ["Fabrication (25%)", "3", "3", "3", "1"],
    ["Simulation feasibility (20%)", "3", "2", "3", "3"],
    ["Gain (15%)", "2", "3", "2", "2"],
    ["Footprint (10%)", "3", "2", "3", "2"],
    ("pick", ["Weighted average", "2.25", "2.65", "2.65", "1.95"]),
], num=(1, 2, 3, 4))}
<p class="copy">Options B and C tied. The 2&times;4 array exceeded the mesh size allowed by the student version of HFSS and could not be simulated reliably, so the 2&times;2 was selected. It improves horizontal coverage over the 1&times;4 array, which had a narrow pattern in simulation.</p>

<h3 id="trade-study-3">Trade Study 3: Connector</h3>
{table(["Option", "Description"], [
    ["A. SMA", "Standard RF connector, typically rated to about 18 GHz"],
    ["B. 3.5 mm", "Precision connector rated to about 26.5 GHz"],
    ["C. SSMA", "Miniature connector rated to about 36 GHz"],
    ("sel", ["<b>D. 2.92 mm (K), solderless edge-launch</b> <span class=badge>Selected</span>", "Precision connector rated to 40 GHz, clamped to the board edge with screws"]),
])}
{table(["Criterion (weight)", "A", "B", "C", "D"], [
    ["Frequency rating (35%)", "1", "2", "2", "3"],
    ["Physical size (30%)", "2", "1", "3", "3"],
    ["Availability (20%)", "3", "2", "2", "2"],
    ["Cost (15%)", "3", "2", "2", "1"],
    ("pick", ["Weighted average", "2.00", "1.80", "2.40", "2.70"]),
], num=(1, 2, 3, 4))}
<p class="copy">SMA is not rated for 24 GHz and the 3.5 mm connector was too large for the board. The 2.92 mm connector is rated to 40 GHz and fits the board edge. The solderless version allows one connector to be moved between board revisions.</p>
</div></section>

<section class="band" id="substrate-change"><div class="in">
<h2>Substrate Change</h2>
<p class="copy">RT/5880 was out of stock when boards were ordered in the fall. The array was redesigned on 20 mil Rogers RO4350B, which was in stock, costs less and meets R-04. The higher dielectric constant reduces the patch size and adds loss, so the array was re-tuned.</p>
{table(["Property", "RT/5880 (spring design)", "RO4350B (final design)"], [
    ["Thickness", "0.254 mm (10 mil)", "0.508 mm (20 mil)"],
    ["&epsilon;<sub>r</sub>", "2.2", "3.48"],
    ["tan&delta;", "0.0009", "0.0037"],
    ["Board size", "17.37 &times; 22.67 mm", "25.9 &times; 24.76 mm"],
    ["Patch size", "4.94 &times; 3.91 mm", "4.10 &times; 3.09 mm"],
])}
</div></section>
"""

# =========================================================== SIMULATION
BODIES["architecture"] = lambda fig, table, todo, MET, OPEN: f"""
{hero("Predicted Product Performance", "Architecture and Simulation", "The array was developed in stages in Ansys HFSS, starting from a hand-sized single patch, with the match and gain checked at each stage before adding elements.")}

<section class="band" id="validation"><div class="in">
<h2>Staged Validation</h2>
<h3 id="hand-calculations">Hand Calculations</h3>
<p class="copy">The patch was first sized by hand with the transmission-line model at f = 24 GHz, then tuned in HFSS. Patch width:</p>
{TEX[4]}
<p class="copy">Effective dielectric constant, for substrate thickness h:</p>
{TEX[5]}
<p class="copy">Length extension from fringing fields, and resonant length:</p>
{TEX[6]}
{TEX[7]}
<p class="copy">Element spacing between columns:</p>
{TEX[8]}
{table(["Parameter", "RT/5880 (h = 0.254 mm, &epsilon;<sub>r</sub> = 2.2)", "RO4350B (h = 0.508 mm, &epsilon;<sub>r</sub> = 3.48)"], [
    ["W, calculated", "4.94 mm", "4.18 mm"],
    ["&epsilon;<sub>eff</sub>", "2.07", "3.03"],
    ["&Delta;L", "0.13 mm", "0.24 mm"],
    ["L, calculated", "4.08 mm", "3.12 mm"],
    ("pick", ["W &times; L, tuned in HFSS", "4.94 &times; 3.91 mm", "4.10 &times; 3.09 mm"]),
], num=(1, 2))}
<h3>Simulation Stages</h3>
<p class="copy">Gain increased as elements were added (8.3 dBi for one patch, 10.2&ndash;10.4 dBi for two, 11.4&ndash;11.5 dBi for four), which confirmed that the feed combined the patches in phase.</p>
{table(["Stage", "Substrate", "S11 at 24 GHz", "Peak realized gain", "Date"], [
    ["Single patch", "RT/5880, 20 mil", "&minus;24 dB", "8.3 dBi", "Mar 2026"],
    ["1&times;4 series array (early layout)", "RT/5880", "&minus;20 dB", "14 dBi", "Mar 2026"],
    ["1&times;2 series array", "RT/5880, 10 mil", "&minus;29 dB", "10.23 dBi", "May 2026"],
    ["2&times;1 corporate array", "RT/5880, 10 mil", "&minus;24 dB", "10.43 dBi", "May 2026"],
    ["2&times;2 center-fed series, spring", "RT/5880, 10 mil", "&minus;20 dB", "11.43 dBi", "May 2026"],
    ("pick", ["2&times;2 center-fed series, final", "RO4350B, 20 mil", "&minus;26 dB", "11.54 dBi", "Fall 2026"]),
], num=(2, 3))}

<h3 id="single-patch">Single Patch</h3>
<p class="copy">The patch was sized with the transmission-line model and simulated alone to confirm resonance at 24 GHz.</p>
{fig("single-model.jpg", "Single patch model.", "frame center")}
{fig("single-s11.jpg", "Single patch S11.", "plot wide")}

<h3 id="series">Series Arrays</h3>
<p class="copy">The 1&times;4 array resonated at 24 GHz but produced a narrow pattern with little horizontal coverage, which led to Trade Study 2. The 1&times;2 array verified the series feed used in each column of the final design.</p>
{fig("x14-model.jpg", "1&times;4 series array.", "frame center")}
{fig("x14-s11.jpg", "1&times;4 S11.", "plot wide")}
{fig("x14-gain.jpg", "1&times;4 gain pattern.", "plot wide")}
{fig("spring-1x2.jpg", "1&times;2 series array.", "frame center")}

<h3 id="two-by-two">2&times;2 Array on RT/5880</h3>
<p class="copy">Two series columns fed from a central T-junction. This was the spring semester design: &minus;20 dB at 24 GHz and 11.43 dBi peak realized gain, with the main beam tilted off broadside.</p>
{fig("spring-2x2.png", "2&times;2 layout, spring.", "frame center")}
{fig("spring-s11.jpg", "2&times;2 S11, spring.", "plot wide")}
{fig("spring-3d.jpg", "2&times;2 gain pattern, spring. The main beam is tilted.", "plot wide")}
</div></section>

<section class="band alt" id="squint"><div class="in">
<h2>Beam Squint Correction</h2>
<p class="copy">The spring design&rsquo;s main beam pointed more than 30&deg; off broadside. The squint appeared on both substrates. HFSS traced it to the connector launch section of the feed: at 2.34 mm, it put the two columns out of phase. The launch section was lengthened to 3.85 mm, approximately half a guided wavelength, and the rest of the feed geometry was reworked around it. During this work the substrate was also changed and mesh convergence problems that had produced misleading results were corrected. The final squint is about 7&deg;.</p>
{TEX[0]}
<div class="grid g2">{fig("squint-before.jpg", "Gain pattern before the correction.", "plot")}{fig("squint-after.jpg", "Gain pattern after the correction.", "plot")}</div>
<div class="grid g2">{fig("feed-old.jpg", "Launch section, spring: 2.34 mm.", "frame")}{fig("feed-new.jpg", "Launch section, fall: 3.85 mm.", "frame")}</div>
</div></section>
<section class="band" id="final-simulation"><div class="in">
<h2>Final Design Simulation</h2>
<p class="copy">Results for the final array on RO4350B.</p>
{table(["Parameter", "Simulated value"], [
    ["Return loss at 24 GHz", "&minus;26 dB"],
    ["&minus;10 dB bandwidth", "About 800 MHz"],
    ["Peak realized gain", "11.54 dBi"],
    ["Beam squint", "About 7&deg;"],
    ["Predicted real-world gain (2&ndash;3 dB losses)", "About 8.5&ndash;10.5 dBi"],
])}
{fig("final-s11.png", "Simulated S11, final 2&times;2 array on RO4350B.", "plot wide")}
{fig("final-3d.png", "Simulated 3D realized gain pattern.", "plot wide")}
{fig("final-polar.png", "Simulated polar gain cuts.", "plot wide")}
</div></section>

"""

# =========================================================== ANTENNA
BODIES["antenna"] = lambda fig, table, todo, MET, OPEN: f"""
{hero("Solution Summary: Antenna PCB", "Antenna Design", "Layout, dimensions, drawings and design files for the final antenna board.")}

<section class="band" id="architecture"><div class="in">
<h2>Layout</h2>
<p class="copy">The antenna is a 2&times;2 array of rectangular patches on RO4350B with a solid ground plane on the back. The signal enters through the edge-launch connector onto a 50 &Omega; microstrip line, which splits at a T-junction into one branch per column. Each branch feeds the lower patch of its column, and a series line from the top of that patch feeds the upper patch. The columns are fed equally and in phase, so the main beam points broadside. The layout was designed and simulated in HFSS and exported to KiCad for fabrication.</p>
<div class="grid g2">
{fig("final-layout.png", "Final layout.", "frame")}
{fig("board-closeup.jpg", "Fabricated board with the 2.92 mm connector.", "")}
</div>
</div></section>

<section class="band alt" id="dimensions"><div class="in">
<h2>Dimensions</h2>
{table(["Parameter", "Value"], [
    ["Substrate", "Rogers RO4350B, &epsilon;<sub>r</sub> = 3.48, tan&delta; = 0.0037"],
    ["Thickness", "0.508 mm (20 mil)"],
    ["Board size", "25.9 &times; 24.76 mm"],
    ["Patch size", "4.10 &times; 3.09 mm (width &times; resonant length)"],
    ["Column spacing", "10 mm center to center (0.8 &lambda;<sub>0</sub>)"],
    ["Patch spacing in a column", "6.17 mm center to center"],
    ["50 &Omega; feed line", "1.12 mm wide"],
    ["Between-series connector", "3.08 &times; 0.28 mm"],
    ["Connector launch section", "3.85 mm"],
    ["Mounting", "4 &times; &oslash;2.2 mm holes for M2 screws; 2 connector screw holes"],
])}
</div></section>

<section class="band" id="drawings"><div class="in">
<h2>Drawings</h2>
<figure class="frame"><a href="img/antenna-drawing.png" target="_blank" rel="noopener"><img src="img/antenna-drawing-preview.png" alt="Fabrication drawing of the 2&times;2 series-fed patch array" loading="lazy"></a><figcaption>Fabrication drawing, RO4350B, 0.508 mm, 2-layer. View A: board, top side. View B: antenna copper. Select to open at full size.</figcaption></figure>
</div></section>

<section class="band alt" id="files"><div class="in">
<h2>Files</h2>
<div class="dl">
<a href="files/antenna.step" download><strong>Antenna board, 3D model (STEP)</strong><span>140 KB</span></a>
<a href="files/antenna-gerbers.zip" download><strong>Gerber and drill files</strong><span>Top and bottom copper, board outline, drill &middot; 2 KB zip</span></a>
<a href="files/antenna-kicad.zip" download><strong>KiCad project</strong><span>2 KB zip</span></a>
<a href="files/antenna-hfss.zip" download><strong>HFSS project</strong><span>RO4350B_2x2_Final.aedt &middot; 72 KB zip</span></a>
<a href="img/antenna-drawing.png" target="_blank" rel="noopener"><strong>Fabrication drawing</strong><span>PNG &middot; 290 KB</span></a>
</div>
<p class="small" style="margin-top:16px">Files for the full assembly: <a href="index.html#files">Project Files</a>.</p>
</div></section>
"""

# =========================================================== ENCLOSURE
BODIES["base"] = lambda fig, table, todo, MET, OPEN: f"""
{hero("Solution Summary: Enclosure", "Enclosure Design", "The 3D-printed base, connector clamp and cover, with drawings and tolerancing.")}
<section class="band" id="assembly" style="padding-top:8px"><div class="in">
<video class="anim" src="img/assembly.mp4" poster="img/assembly-poster.jpg" autoplay muted loop playsinline aria-label="Assembly sequence: inserts into the base, antenna and connector, screws, cover"></video>
<p class="small" style="margin-top:12px">Assembly sequence: heat-set inserts, antenna and connector, screws, cover.</p>
</div></section>

<section class="band alt" id="details"><div class="in">
<h2>Base</h2>
<p class="copy">The base is printed in PLA. The board sits in a pocket and is fixed with four M2 screws into brass heat-set inserts. The first base had 0.88 mm walls; heat-setting the inserts softens the surrounding PLA and walls that thin could warp, so they were increased to 2.08 mm.</p>
<div class="grid g2">
{fig("base-holes.jpg", "Base without inserts: board pocket, insert holes and connector cradle.")}
<div>{table(["Parameter", "Value"], [
    ["Process", "FDM 3D printing"],
    ["Material", "PLA"],
    ["Internal cavity", "26.35 &times; 25.35 mm"],
    ["Wall height", "5.50 mm"],
    ["Wall thickness", "2.08 mm (first version 0.88 mm)"],
    ["Insert holes", "&oslash;3.41 mm with &oslash;4.44 lead-in, 4.5 mm deep"],
    ["Inserts", "M2 brass, heat-set"],
    ["Screws", "M2 &times; 5 mm stainless, pan head"],
])}</div>
</div>
</div></section>

<section class="band" id="clamp"><div class="in">
<h2>Connector Clamp</h2>
<p class="copy">The connector sits in a cradle in the base. A C-clip snaps around the connector neck, and ribs in front of and behind the connector body prevent axial movement. Cable loads are carried by the base rather than the board (R-05).</p>
{fig("clamp-closeup.jpg", "Connector in the cradle, cover removed.")}
<div class="grid g2">
{fig("cclip-section.jpg", "Section across the C-clip.", "frame")}
{fig("clamp-section.jpg", "Section along the connector axis.", "frame")}
</div>
</div></section>

<section class="band alt" id="cover"><div class="in">
<h2>Cover</h2>
<p class="copy">The cover sits over the patches and acts as a radome, so it must be transparent at 24 GHz. It is printed in ABS, a low-loss plastic, with a 0.88 mm wall. It attaches with four snap-fit tabs: a notch in each tab engages a bump on the base wall.</p>
<div class="grid g2">
{fig("snap-lifted.jpg", "Snap-fit tab with the cover partially lifted.")}
</div>
</div></section>

<section class="band" id="drawings"><div class="in">
<h2>Drawings</h2>
<div class="grid g2">
{fig("assembled.jpg", "Assembled view.")}
{fig("exploded.jpg", "Exploded view: cover, screws, antenna and connector, heat-set inserts, base.")}
</div>
<div class="grid g2" style="margin-top:56px">
<figure class="frame"><a href="img/base-drawing-clean.png" target="_blank" rel="noopener"><img src="img/base-drawing-clean.png" alt="Dimensioned drawing of the enclosure base" loading="lazy"></a><figcaption>Enclosure base, sheet 1 of 2. Select to enlarge.</figcaption></figure>
<figure class="frame"><a href="img/lid-drawing-clean.png" target="_blank" rel="noopener"><img src="img/lid-drawing-clean.png" alt="Dimensioned drawing of the enclosure lid" loading="lazy"></a><figcaption>Enclosure lid, sheet 2 of 2. Select to enlarge.</figcaption></figure>
</div>
<p class="small" style="margin-top:20px">Tolerancing for both parts is in <a href="#gdt">GD&amp;T</a>.</p>
</div></section>

<section class="band alt" id="gdt"><div class="in">
<h2>GD&amp;T</h2>
<h3 id="gdt-base">Base</h3>
<div class="grid g2">
<figure class="frame"><a href="img/base-drawing.png" target="_blank" rel="noopener"><img src="img/base-drawing.png" alt="Base drawing with GD&amp;T callouts" loading="lazy"></a><figcaption>Enclosure base, sheet 1 of 2. Select to enlarge.</figcaption></figure>
<div>{table(["Control", "Callout", "Purpose"], [
    ["Datums", "A, B, C", "A: inner PCB floor. B: coaxial connector cutout. C: back inner wall."],
    ["Flatness", "&#x23E5; 0.15", "Keeps the inner floor (A) flat so the circuit board sits level."],
    ["True position", "&#x2316; &oslash;0.25 | A | B | C", "Locates the four corner screw holes (4&times; &oslash;3.41) relative to the board."],
    ["Concentricity", "&#x25CE; &oslash;0.25 | B | C", "Centers the connector C-clip (R5 / R3.3) on the board&rsquo;s feed line."],
])}</div>
</div>
<h3 id="gdt-lid">Lid</h3>
<div class="grid g2">
<figure class="frame"><a href="img/lid-drawing.png" target="_blank" rel="noopener"><img src="img/lid-drawing.png" alt="Lid drawing with GD&amp;T callouts" loading="lazy"></a><figcaption>Enclosure lid, sheet 2 of 2. Select to enlarge.</figcaption></figure>
<div>{table(["Control", "Callout", "Purpose"], [
    ["Datums", "D, E, F", "D: top outer flat face. E: side clip wall. F: front wall."],
    ["Flatness", "&#x23E5; 0.15", "Keeps the top outer surface (D) flat on the 3D printer bed."],
    ["Parallelism", "&#x2225; 0.20 | D", "Keeps the 0.88 mm roof and the bottom rim parallel to the top face (D)."],
    ["True position", "&#x2316; &oslash;0.30 | D | F", "Locates the four side clips."],
    ["True position", "&#x2316; &oslash;0.25 | D | E", "Locates the front connector arch (R4 / R5.76)."],
])}</div>
</div>
</div></section>

<section class="band" id="files"><div class="in">
<h2>Files</h2>
<div class="dl">
<a href="files/enclosure-assembly-step.zip" download><strong>Enclosure and antenna assembly, 3D model (STEP)</strong><span>Base, cover, antenna, connector, fasteners &middot; 1.3 MB zip</span></a>
<a href="img/base-drawing-clean.png" target="_blank" rel="noopener"><strong>Base drawing</strong><span>PNG &middot; sheet 1 of 2</span></a>
<a href="img/lid-drawing-clean.png" target="_blank" rel="noopener"><strong>Lid drawing</strong><span>PNG &middot; sheet 2 of 2</span></a>
<a href="img/base-drawing.png" target="_blank" rel="noopener"><strong>Base GD&amp;T drawing</strong><span>PNG</span></a>
<a href="img/lid-drawing.png" target="_blank" rel="noopener"><strong>Lid GD&amp;T drawing</strong><span>PNG</span></a>
</div>
<p class="small" style="margin-top:16px">Files for the full project: <a href="index.html#files">Project Files</a>.</p>
</div></section>
"""

# =========================================================== TESTING
BODIES["testing"] = lambda fig, table, todo, MET, OPEN: f"""
{hero("Test Plan; Test Results", "Testing", "Radiated tests performed at General Dynamics on December 7, 2026, without the cover, with the antenna used as both receiver and transmitter against a 20 dBi reference horn.")}

<section class="band" id="plan"><div class="in">
<h2>Test Plan</h2>
{table(["Test", "Requirements", "Cases", "Data collected", "Instruments", "Analysis"], [
    ["1. Radiated link at 24 GHz", "R-01, R-02", "Antenna as receiver, then as transmitter; no cover", "Received power at 24.000 GHz (5 kHz span, 10 Hz RBW)", "Two Keysight FieldFox analyzers (N9918A/B), 20 dBi horn", "Link budget solved for realized gain, compared with HFSS"],
    ["2. Band response", "R-01, R-07", "Source stepped across 23.4&ndash;24.6 GHz; 100 MHz and 1.2 GHz spans", "Received level on max hold", "Same as Test 1", "Variation in received level across the band"],
    ["3. Strain relief", "R-05", "10 pulls on the cable", "Connector seated; board position", "Hand pull", "Pass if the connector stays seated and the board does not shift"],
])}
</div></section>

<section class="band alt" id="setup"><div class="in">
<h2>Test Setup</h2>
<p class="copy">One FieldFox generated a 24 GHz tone at &minus;10 dBm, routed through a cable to the reference horn. The antenna under test, about 3 m away, was connected through a second cable to a FieldFox in spectrum analyzer mode. The roles were then reversed.</p>
{fig("test-setup.png", "Test setup.", "plot center")}
</div></section>

<section class="band" id="results"><div class="in">
<h2>Results</h2>
{table(["Requirement", "Target", "Simulated", "Test result", "Status"], [
    ["R-01 Operating frequency", "24 GHz", "Clean dip at 24 GHz", "Clean signal at 24 GHz", MET],
    ["R-02 Gain", "&ge; 8 dBi", "11.54 dBi", "&asymp; 8&ndash;10 dBi (estimated)", MET],
    ["R-03 Return loss (S11)", "&lt; &minus;10 dB", "&minus;26 dB", "Implied from the signal peak", MET],
    ["R-04 Dielectric constant", "&lt; 3.5", "&ndash;", "3.48 (RO4350B)", MET],
    ["R-05 Strain relief", "Reduced load on the PCB", "Built-in clamp", "No slip of the cable in the clamp", MET],
    ["R-06 Budget", "&le; $1,000", "&ndash;", "$578", MET],
    ["R-07 Bandwidth (&minus;10 dB)", "&ge; 500 MHz", "800 MHz", "Falls off around 1 GHz", MET],
    ["R-08 Simulated gain", "11&ndash;12 dBi", "11.54 dBi", "&ndash;", MET],
    ["R-09 With cover / on body", "&lt; 3 dB degradation", "&ndash;", "&ndash;", OPEN],
    ["R-10 Real-world gain", "&ge; 10 dBi", "11.54 dBi", "&asymp; 8&ndash;10 dBi (estimated)", '<span class="warn">Possibly met</span>'],
])}
<h3 id="received">Received Signal at 24 GHz</h3>
<p class="copy">With a 5 kHz span and 10 Hz resolution bandwidth, the receiver showed a single peak at 24.000 GHz. The marker read &minus;72.43 dBm with a noise floor near &minus;120 dBm.</p>
{fig("ff-24ghz.png", "FieldFox N9918A, 5 kHz span at 24 GHz. Marker M1: &minus;72.43 dBm at 24.000 GHz.", "frame center")}
</div></section>

<section class="band alt" id="gain"><div class="in">
<h2>Realized Gain</h2>
<p class="copy">The antenna gain G is the only unknown in the link budget.</p>
{fig("link-diagram.png", "Test link with the values used in the link budget.", "plot center")}
{table(["Stage", "Value"], [
    ["Transmit power (FieldFox setting)", "&minus;10 dBm"], ["Cable A", "&minus;10 dB"], ["Reference horn", "+20 dBi"],
    ["Free-space path loss, about 3 m at 24 GHz", "&minus;70 dB"], ["Antenna under test", "G"], ["Cable B", "&minus;10 dB"],
    ("pick", ["Received power (marker at 24 GHz)", "&minus;72 dBm"]),
], num=(1,))}
{TEX[1]}
{TEX[2]}
<p class="copy">The General Dynamics engineers estimated about 10 dBi from the same setup, so the realized gain is reported as about 8&ndash;10 dBi. Cable losses and distance were taken from the test setup and not measured separately; an error of 1 dB in either changes the gain estimate by 1 dB. The upper end of the estimate reaches 10 dBi, so R-10 may also be met, but confirming it needs a calibrated measurement.</p>
</div></section>

<section class="band" id="band"><div class="in">
<h2>Band Response</h2>
<p class="copy">With the source stepped across 23.4&ndash;24.6 GHz and the receiver on max hold, the received level varied from about &minus;67 dBm at the low end to about &minus;71 dBm at the high end.</p>
<div class="grid g2">{fig("ff-wide.png", "23.4&ndash;24.6 GHz, 10 kHz RBW. Blue: max hold during the source sweep. Yellow: noise floor.", "frame")}{fig("ff-100mhz.png", "100 MHz span around 24 GHz, 1 kHz RBW.", "frame")}</div>
</div></section>

<section class="band alt" id="comparison"><div class="in">
<h2>Comparison with Simulation</h2>
{table(["Quantity", "Predicted", "Measured", "Difference"], [
    ["Frequency", "24.0 GHz", "Signal received at 24.000 GHz", "None"],
    ["Realized gain", "11.54 dBi", "About 8&ndash;10 dBi", "1.5&ndash;3.5 dB lower"],
    ["Band response", "About 800 MHz at &minus;10 dB", "Falls off around 1 GHz", "0&ndash;200 MHz wider"],
])}
<p class="copy">The measured gain is at the upper end of the 2&ndash;3 dB loss allowance. The edge-launch connector transition, modeled as ideal in HFSS, is the most likely source of additional loss. The higher received level at the low end of the band may indicate a small resonance shift from fabrication tolerance, although the horn response also affects the slope. Cable losses, distance and alignment add uncertainty.</p>
</div></section>

<section class="band" id="open"><div class="in">
<h2>Measurements Still Open</h2>
<p class="copy">We ran both RF tests as planned. A few measurements we had hoped to add did not fit in the session at General Dynamics, and they are listed below for future work.</p>
{table(["Not yet measured", "Why", "Effect on results"], [
    ["Link with the ABS cover on", "Wasn&rsquo;t time to test", "Radome loss still unknown"],
    ["Body proximity degradation", "No simulation to compare to", "Wearability and safety unconfirmed"],
])}
</div></section>
"""

# =========================================================== MANUFACTURING
BODIES["manufacturing"] = lambda fig, table, todo, MET, OPEN: f"""
{hero("Solution Summary: Part Selections and Total Cost", "Manufacturing, Parts and Cost", "PCB fabrication, printed parts, assembly procedure, parts list and prototype cost.")}

<section class="band" id="pcb"><div class="in">
<h2>PCB Fabrication</h2>
<p class="copy">PCBWay fabricated 20 boards on RO4350B and sponsored $160 of the order. The boards were received on November 16, 2026.</p>
{table(["Date", "Vendor", "Outcome"], [
    ["May 2026", "Sierra Circuits", "Material out of stock"],
    ["Oct 2026", "Advanced PCB", "$650 budget for 10 boards"],
    ("pick", ["Oct 2026", "PCBWay", "20 boards, $320 after a $160 sponsorship"]),
])}
<div class="eqh">{fig("board-bare.jpg", "Fabricated board as received.")}{fig("board-closeup.jpg", "Fabricated board with the 2.92 mm connector.")}</div>
</div></section>

<section class="band alt" id="printing"><div class="in">
<h2>Printed Parts</h2>
{table(["Part", "Material", "Reason"], [
    ["Base", "PLA", "Fast, accurate printing for iteration; non-conductive"],
    ["Cover", "ABS", "Acts as the radome; low loss at 24 GHz"],
])}
</div></section>

<section class="band" id="assembly"><div class="in">
<h2>Assembly</h2>
<ol class="steps">
<li>Heat-set the four M2 brass inserts into the base.</li>
<li>Clamp the edge-launch connector onto the board edge with its two screws, with the pin centered on the feed line.</li>
<li>Place the board in the base and fix it with four M2 &times; 5 mm screws.</li>
<li>Press the connector into the cradle until the C-clip engages.</li>
<li>Snap the cover onto the base.</li>
</ol>
<div class="grid g2" style="margin-top:40px;align-items:center">
{fig("exploded.jpg", "Exploded view.")}
<figure><video src="img/assembly-crop.mp4" poster="img/assembly-crop-poster.jpg" autoplay muted loop playsinline aria-label="Assembly sequence" style="width:100%;display:block"></video><figcaption>Assembly sequence.</figcaption></figure>
</div>
<h3>Finished Prototype</h3>
<div class="grid g3">{fig("proto-open.jpg", "Board and connector in the base, cover off.")}{fig("proto-closed.jpg", "Cover on.")}{fig("proto-worn.jpg", "Antenna on a jacket, for scale.")}</div>
</div></section>

<section class="band alt" id="parts"><div class="in">
<h2>Parts List</h2>
{table(["Item", "Part", "Material / specification"], [
    ["1", "Enclosure base", "PLA, FDM 3D printed"],
    ["2", "Cover", "ABS, FDM 3D printed, snap fit"],
    ["3", "Antenna PCB", "Rogers RO4350B, 0.508 mm"],
    ["4", "Edge-launch connector", "SV Microwave 1521-60201, 2.92 mm female, solderless, rated to 40 GHz"],
    ["5", "Cable assembly", "SV Microwave 7015-2120, 2.92 mm male&ndash;male, 500 mm"],
    ["6", "Threaded inserts", "M2 brass, heat-set"],
    ["7", "Screws", "M2 &times; 5 mm stainless, pan head"],
])}
</div></section>

<section class="band" id="cost"><div class="in">
<h2>Cost</h2>
{table(["Item", "Qty", "Cost"], [
    ["Antenna PCBs, RO4350B (PCBWay)", "20", "$320 (after $160 sponsorship)"],
    ["2.92 mm edge-launch connector", "1", "$61"],
    ["2.92 mm male&ndash;male cable, 500 mm", "1", "$179"],
    ["M2 heat-set inserts and screws", "1 pack each", "$18"],
    ["ABS and PLA filament", "&ndash;", "&ndash;"],
    ("total", ["Total", "", "$578"]),
], num=(1, 2))}
<p class="small">Budget: $1,000 (R-06).</p>
</div></section>
"""

# =========================================================== NEXT STEPS
BODIES["next"] = lambda fig, table, todo, MET, OPEN: f"""
{hero("Next Steps", "Next Steps", "Work required to develop the antenna into a wearable radio.")}

<section class="band" id="radome"><div class="in">
<h2>Radome</h2>
<p class="copy">Repeat the radiated link test and run an S11 sweep with the ABS cover installed, and compare with the uncovered results to measure detuning and loss through the cover.</p>
</div></section>

<section class="band alt" id="body"><div class="in">
<h2>On-Body Performance</h2>
<p class="copy">Model the body with a tissue phantom in HFSS, then test on a phantom or a person to verify on-body gain loss against R-09 (&le; 3 dB) and confirm that exposure is within legal limits.</p>
</div></section>

<section class="band" id="radio"><div class="in">
<h2>Full Radio System</h2>
<p class="copy">Design a full PCB with a 24 GHz transmitter, receiver and supporting electronics, and test a data link between two wearable units.</p>
</div></section>

<section class="band alt" id="packaging"><div class="in">
<h2>Packaging</h2>
<p class="copy">Move to a more durable enclosure material, design the strap and integration with the user&rsquo;s equipment, and simulate and test durability: drops, flexing, temperature, moisture, and repeated use of the snap fits and connector clamp.</p>
</div></section>


"""
