# Your flight notes, explained: the video script

*The script of `Flight notes explained.mp4`, made by `../make_video.py`. Each `##` heading is a chapter: one per flight note, in the order of `../Flight notes - answers.md`, which every number here comes from. Its `html` block is the picture on screen; each turn's `[n]` says which step of the picture is shown while it is spoken. A part marked `data-step="n"` appears at step n and stays; `data-step="a-b"` shows only from step a to step b. The part being spoken about is outlined in orange. Maths between dollar signs is typeset with KaTeX.*

## Your flight notes, explained
eyebrow: Nottingham's buses against random graphs

```html
<div class="qcard" data-step="0-0">
  <div class="who">The day before the talk</div>
  <div class="q">All 24 of your flight notes, answered in full</div>
  <div class="where">With the maths on screen as it is explained. Each note is a chapter.</div>
</div>
<div data-step="1">{{contents}}</div>
<div class="card navy" data-step="2" style="margin-top:22px">
  <p><b>How the maths is backed up.</b> All the maths is about the <b>undirected</b> graph: a link joins two stops, whichever way the buses run. Every step is <b>proved</b> here or <b>cited</b> to a published result. Rough approximations are labelled <b>estimate</b>.</p>
</div>
```

**Emma:** [0] This video answers every note you wrote on the flight: all twenty-four of them, in full, with the maths on screen as George explains it.

**George:** [1] Each note is a chapter, in the same order as the written answers sheet, so you can jump straight to the one you want. Your notes used the old seven-slide numbering. The deck now has nine talk slides and backups ten to twenty, and each chapter says where its answer is in the deck.

**George:** [2] One thing holds throughout. All the maths is about the undirected graph, where a link joins two stops whichever way the buses run. Every step is either proved here or cited to a published result, and rough approximations are called estimates. The written version, with every formula, is Flight notes, answers, next to the revision pack.

## Note 1 · Why undirected, when 91% of links are one way?
eyebrow: Note 1 · Slide 2 and backup 10

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 1</div>
  <div class="q">“If 91% of links are one way then why undirected not directed”</div>
</div>
<div class="swap">
<div class="cols c50" data-step="1-3">
  <div class="stack">
    <div class="card" data-step="1">
      <h3>Short answer</h3>
      <p>Undirected fits what the talk asks: <b>which stops are joined, how clustered they are, which areas they form</b>. The directed version, run as a check, gives the same corridors and almost the same communities. Direction matters for <b>journey times</b>: next.</p>
    </div>
    <div class="card" data-step="2">
      <h3>Why so many links are one way</h3>
      <svg width="770" height="170" viewBox="0 0 770 170">
        <defs>
          <marker id="n1a" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#B4491A"/></marker>
          <marker id="n1b" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#2A78D6"/></marker>
        </defs>
        <rect x="10" y="62" width="750" height="46" rx="8" fill="#DDD8CC"/>
        <line x1="30" y1="85" x2="740" y2="85" stroke="#FCFCFA" stroke-width="3" stroke-dasharray="16 12"/>
        <line x1="40" y1="44" x2="720" y2="44" stroke="#B4491A" stroke-width="4" marker-end="url(#n1a)"/>
        <line x1="730" y1="126" x2="50" y2="126" stroke="#2A78D6" stroke-width="4" marker-end="url(#n1b)"/>
        <circle cx="230" cy="44" r="12" fill="#14213D"/><circle cx="520" cy="44" r="12" fill="#14213D"/>
        <circle cx="300" cy="126" r="12" fill="#14213D"/><circle cx="590" cy="126" r="12" fill="#14213D"/>
        <text x="230" y="22" font-size="21" text-anchor="middle" fill="#4A5568">Elm Rd</text>
        <text x="520" y="22" font-size="21" text-anchor="middle" fill="#4A5568">Oak St</text>
        <text x="300" y="162" font-size="21" text-anchor="middle" fill="#4A5568">Elm Rd</text>
        <text x="590" y="162" font-size="21" text-anchor="middle" fill="#4A5568">Oak St</text>
      </svg>
      <p class="small">Poles more than 35 m apart (staggered stops, wide roads) are separate stops, each serving one direction. Of the <b>2,261</b> one-way links, the buses back run between the same-name stops opposite for <b>50%</b>, within 150 m of each end for <b>80%</b>, within 250 m for <b>96%</b>.</p>
    </div>
  </div>
  <div class="stack">
    <div class="card" data-step="3">
      <h3>The talk's questions are about shape</h3>
      <p>A one-way link still joins the same two places, and the area a stop belongs to doesn't depend on which way the bus goes.</p>
      <p>The undirected models come with exact, <b>proved</b> theory, which the talk uses:</p>
      <ul class="small"><li>the handshake lemma and Poisson degrees (notes 6 and 23)</li><li>ν and the loop counts (note 7)</li><li>the swap chain (note 5)</li><li>modularity and Louvain (notes 9 and 12)</li></ul>
    </div>
  </div>
</div>
<div class="cols c55" data-step="4">
  <div class="card" data-step="4">
    <h3>The check: respecting direction</h3>
    <table>
      <tr><th></th><th>Undirected (the talk)</th><th>Respecting direction</th></tr>
      <tr><td>Links</td><td>2,474</td><td>2,687 arcs: 213 links run both ways (426 arcs), 2,261 one way</td></tr>
      <tr><td>Connected</td><td>1 piece</td><td>8 strongly connected pieces; the largest holds 1,957 of the 1,964 stops</td></tr>
      <tr><td>Communities</td><td>34, $Q=0.92$</td><td>31, agreeing with the 34 at NMI 0.84</td></tr>
      <tr><td>Top betweenness</td><td>Ring road and Trent Bridge</td><td>The same corridors: 5 of the top 10 the same. One-way city loops (Maid Marian Way, Pryzm) move up</td></tr>
      <tr><td>Mean journey, no waiting</td><td>32.3 min</td><td>44.1 min (34.9 with walking links)</td></tr>
    </table>
  </div>
  <div class="stack">
    <div class="card navy" data-step="5">
      <h3>Where direction matters: journey time</h3>
      <p>About <b>+12 minutes</b> on an average journey: 44.1 against 32.3, mostly because the way back uses the other side of the road. Once you can walk across: 34.9.</p>
      <p>It belongs with waiting times, in the journey-time part of the project: <b>next</b>.</p>
    </div>
    <div class="card" data-step="5">
      <p class="small">In the deck: slide 2 gives the 91%; backup 10 has this table, without a formula. The directed check uses directed modularity, from Leicht and Newman (2008).</p>
    </div>
  </div>
</div>
</div>
```

**Emma:** [0] Note one. Ninety-one per cent of the links are one way, so why is the graph undirected and not directed?

**George:** [1] Short answer: undirected is the right model for what the talk asks: which stops are joined, how clustered they are, and which areas they form. I ran the directed version as a check, and it gives the same corridors and almost the same communities. Direction matters for journey times, and those are a next step.

**Emma:** [2] But why are so many links one way in the first place?

**George:** [2] A link joins two stops that a bus serves one after the other, and it's one way if buses run it in one direction only. Mostly, the two directions use poles more than 35 metres apart: staggered stops, or wide roads. Then each side of the road is its own stop, and carries one direction.

**George:** [2] I checked each of the 2,261 one-way links. For half of them, the buses back run between the same-name stops on the other side of the road. For 80%, they run between stops within 150 metres of each end, and for 96% within 250 metres. So one way mostly means the buses back use the other side of the road, not that you can't get back.

**George:** [3] And the talk's questions are about shape. A one-way link still joins the same two places, and the area a stop belongs to doesn't depend on which way the bus goes. The undirected models also come with exact, proved theory, which the talk uses: the handshake lemma and Poisson degrees, nu and the loop counts, the swap chain, and modularity with Louvain.

**Emma:** [4] And the check itself?

**George:** [4] I scored the network again respecting direction. That gives 2,687 one-way arcs, because 213 links run both ways, which makes 426 arcs, and 2,261 run one way. Respecting direction there are 8 strongly connected pieces, and the largest holds 1,957 of the 1,964 stops.

**George:** [4] Directed Louvain finds 31 communities, which agree with the undirected 34 at an NMI of 0.84. And betweenness finds the same corridors: 5 of the top 10 stops are the same. City-centre stops on one-way loops, like Maid Marian Way and Pryzm, move up.

**George:** [5] Where direction does matter is journey time. Following the direction of travel adds about 12 minutes to an average journey: 44.1 minutes against 32.3. That's mostly because the return trip uses the other side of the road. Once you can walk across, the mean is 34.9. So it belongs with waiting times, in the journey-time part of the project, which is next.

**George:** [5] In the deck, slide two gives the 91%, and backup ten has this table, without a formula. The directed check uses directed modularity, from a 2008 paper that's cited on the screen.

## Note 2 · Why merge same-name stops within 35 m?
eyebrow: Note 2 · Slide 2 and backup 10

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 2</div>
  <div class="q">“Why merge 35 metres same name, I understand how it helps for shortest path and weights at choke areas like Trent Bridge”</div>
</div>
<div class="swap">
  <div class="cols c50" data-step="1-3">
    <div class="stack">
      <div class="card" data-step="1">
        <h3>Short answer</h3>
        <p>A passenger thinks of “the stop” as one place, whichever side of the road they stand on. So two poles are one stop if they have <b>the same name and are within 35 m</b>.</p>
        <p>35 m is about the <b>median</b> distance from a pole to its nearest same-name pole (36.7 m): it joins poles facing each other across a road, and keeps staggered or distant ones apart.</p>
      </div>
      <div class="card" data-step="2">
        <h3>Why “same name”</h3>
        <p>Operators name a stop after the place. The two sides of a road share a name; different boarding points have different names.</p>
        <ul class="small"><li>Bulwell Bus Station's stands A–H have different names, so they stay separate stops.</li><li>Two roads close together are not joined. Merging by distance alone would glue them.</li></ul>
      </div>
    </div>
    <div class="stack">
      <div class="card" data-step="3">
        <h3>Why 35 m: the measurement</h3>
        <ol class="small" style="margin-left:30px">
          <li>On the study day <b>2,414</b> poles are served; <b>1,848</b> share their name with another served pole.</li>
          <li>For each of those, measure the distance to the nearest pole with the same name.</li>
          <li>The median is <span class="hl">36.7 m</span>; the middle half lies between 19 and 66 m.</li>
          <li>So half the poles have a same-name partner within about 35 m: the distance across a road.</li>
        </ol>
        <p style="margin-top:10px"><b>Woodborough Road</b> has three poles: two 18 m apart become one stop, with <b>999 buses a day</b>; the third, 58 m away, stays separate.</p>
        <p class="small" style="margin-top:8px">Applied in chains (union–find): if A is within 35 m of B, and B of C, all three are one stop.</p>
      </div>
    </div>
  </div>
  <div class="cols c45" data-step="4">
    <div class="stack">
      <div class="card" data-step="4">
        <h3>What merging changes</h3>
        <table>
          <tr><th></th><th class="num">No merging</th><th class="num">35 m (used)</th></tr>
          <tr><td>Stops</td><td class="num">2,414</td><td class="num">1,964</td></tr>
          <tr><td>Links</td><td class="num">2,708</td><td class="num">2,474</td></tr>
          <tr><td>Triangles</td><td class="num">14</td><td class="num">54</td></tr>
          <tr><td>Clustering</td><td class="num">0.007</td><td class="num">0.028</td></tr>
          <tr><td>Diameter (stops)</td><td class="num">111</td><td class="num">102</td></tr>
          <tr><td>Mean path (stops)</td><td class="num">37.1</td><td class="num">34.2</td></tr>
        </table>
        <p class="small" style="margin-top:8px">Journeys can change route there, so paths shorten; loops close, so triangles appear.</p>
      </div>
      <div class="card" data-step="5">
        <h3>Trent Bridge</h3>
        <p class="small">The two Victoria Embankment poles are <b>43 m</b> apart: two stops, one per direction (401 and 403 buses a day). The busier has $b=0.19$, a fifth of all shortest paths, so the result doesn't depend on merging there. The Crown on Western Blvd: two poles 45 m apart.</p>
      </div>
    </div>
    <div class="card" data-step="6">
      <h3>It is robust</h3>
      <table style="font-size:23px">
        <tr><th>Rule</th><th class="num">Stops</th><th class="num">Links</th><th class="num">Diam.</th><th class="num">Mean path</th><th class="num">Clust.</th></tr>
        <tr class="strong"><td>Same name, 35 m (used)</td><td class="num">1,964</td><td class="num">2,474</td><td class="num">102</td><td class="num">34.2</td><td class="num">0.028</td></tr>
        <tr><td>No merging</td><td class="num">2,414</td><td class="num">2,708</td><td class="num">111</td><td class="num">37.1</td><td class="num">0.007</td></tr>
        <tr><td>Same name, 50 m</td><td class="num">1,815</td><td class="num">2,325</td><td class="num">102</td><td class="num">34.0</td><td class="num">0.041</td></tr>
        <tr><td>Same name, 100 m</td><td class="num">1,588</td><td class="num">2,036</td><td class="num">102</td><td class="num">33.9</td><td class="num">0.079</td></tr>
        <tr><td>Same name, 200 m</td><td class="num">1,496</td><td class="num">1,911</td><td class="num">102</td><td class="num">33.5</td><td class="num">0.107</td></tr>
        <tr><td>35 m, plus any poles within 100 m</td><td class="num">1,263</td><td class="num">1,581</td><td class="num">98</td><td class="num">30.6</td><td class="num">0.099</td></tr>
      </table>
      <p class="small" style="margin-top:10px">Once facing poles are joined, the diameter (98–102) and mean path (31–34) hardly move. Clustering grows with the radius, but every version is far above random graphs (about 0.001).</p>
      <p class="small" style="margin-top:6px">In the deck: slide 2 states the rule; backup 10 has this table and the median. Numbers: <code>code/merge_radius.py</code>.</p>
    </div>
  </div>
</div>
```

**Emma:** [0] Note two. Why merge stops with the same name within 35 metres?

**George:** [1] Because a passenger thinks of the stop as one place, whichever side of the road they stand on. So two poles count as one stop if they have the same name and are within 35 metres. 35 metres is about the median distance from a pole to its nearest same-name pole, which is 36.7 metres. It joins the pairs that face each other across a road, and keeps apart the ones that are staggered or further away.

**George:** [2] Why same name? Operators name a stop after the place. The two sides of a road share a name, and different boarding points have different names. Bulwell Bus Station's stands, A to H, have different names, so they stay separate stops. And two roads close together are not joined. Merging by distance alone would glue those together.

**George:** [3] Why 35 metres? It's measured. On the study day 2,414 poles are served, and 1,848 of them share their name with another served pole. For each of those, I measured the distance to the nearest pole with the same name. The median is 36.7 metres, and the middle half lies between 19 and 66 metres. So half the poles have a same-name partner within about 35 metres: the distance across a road.

**George:** [3] For example, Woodborough Road has three poles. Two are 18 metres apart and become one stop, with 999 buses a day. The third is 58 metres away, and stays separate. And the rule is applied in chains: if pole A is within 35 metres of B, and B within 35 metres of C, all three become one stop.

**Emma:** [4] What does merging change?

**George:** [4] Without it, a two-way road is two parallel strands that meet only at the ends. Merging takes the network from 2,414 stops and 2,708 links to 1,964 stops and 2,474 links. Triangles go from 14 to 54, and clustering from 0.007 to 0.028. The diameter drops from 111 stops to 102, and the mean path from 37.1 to 34.2.

**George:** [4] Two things happen once both sides of a road are one stop. A journey can change between routes there, so paths get shorter. And loops close, so triangles appear.

**George:** [5] Now Trent Bridge, which you mentioned. The two Victoria Embankment poles are 43 metres apart, so they stay two stops, one for each direction, with 401 and 403 buses a day. The crossing still stands out: the busier pole has a betweenness of 0.19, a fifth of all shortest paths. So the Trent Bridge result doesn't depend on merging there. The Crown on Western Boulevard is the same: two poles 45 metres apart.

**George:** [6] And the result is robust. The table builds the same graph with other rules: no merging, same name within 50, 100 or 200 metres, and 35 metres plus any poles within 100 metres. Once facing poles are joined, the diameter stays between 98 and 102 stops, and the mean path between 31 and 34. Clustering grows with the radius, because merging closes loops, but every version is far above random graphs, which have about 0.001.

**George:** [6] In the deck, slide two states the rule, and backup ten has this table and the median. The numbers come from the merge-radius script in the code folder.

## Note 3 · Where is the ring road?
eyebrow: Note 3 · Slide 4

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 3</div>
  <div class="q">“Where is the ring road, more context on that”</div>
</div>
<div class="cols c40">
  <div class="figure" data-step="1">
    <img src="../../deck/assets/betweenness_map.png" style="height:690px">
    <div class="cap">Betweenness by travel time. The dark arc is the A6514.</div>
  </div>
  <div class="swap">
    <div class="stack" data-step="1-2">
      <div class="card" data-step="1">
        <h3>The A6514, Nottingham's outer ring road</h3>
        <p class="small">About 3–4 km out. From the A52 near the Queen's Medical Centre in the west, north along <b>Middleton Blvd</b> and <b>Western Blvd</b>, then east along <b>Valley Road</b> towards the A60, Mansfield Road. It links suburbs without passing through the centre.</p>
      </div>
      <div class="card" data-step="2">
        <h3>The top stops by betweenness</h3>
        <table style="font-size:22px">
          <tr><th>Stop</th><th class="num">$b$</th><th class="num">Buses a day</th><th class="num">km out</th></tr>
          <tr class="strong"><td>Western Blvd, Bluecoat School</td><td class="num">0.255</td><td class="num">65</td><td class="num">3.2</td></tr>
          <tr><td>Valley Rd, Edwards Lane</td><td class="num">0.224</td><td class="num">69</td><td class="num">3.9</td></tr>
          <tr><td>Western Blvd, Chalfont Drive</td><td class="num">0.223</td><td class="num">58</td><td class="num">3.0</td></tr>
          <tr><td>Five more: Aspley Gdns, Newlyn Dr, Radford Rd, Western Blvd Nuthall Rd, Newport Dr</td><td class="num">0.215–0.222</td><td class="num">29–65</td><td class="num">3.1–3.4</td></tr>
          <tr><td>Trent Bridge, Victoria Embankment</td><td class="num">0.188</td><td class="num">401</td><td class="num">1.7</td></tr>
          <tr><td>Western Blvd, The Crown</td><td class="num">0.186</td><td class="num">125</td><td class="num">2.8</td></tr>
        </table>
        <p class="small" style="margin-top:6px">All but Trent Bridge are 2.8–3.9 km out, on or beside the north-west arc.</p>
      </div>
    </div>
    <div class="stack" data-step="3">
      <div class="card" data-step="3">
        <h3>Which buses run along it</h3>
        <p class="small">At Western Blvd, Bluecoat School: routes 53 (30 a day), 54 (14), 55 (13), A2 (7) and 53B (1) run <b>along</b> it. Busier routes <b>cross</b> it: route 28 (pink) makes 191 of the 249 calls at The Crown's two poles.</p>
      </div>
      <div class="card" data-step="4">
        <h3>Why it carries so many shortest paths</h3>
        <p class="small">From the south-west (Clifton, Beeston) to the north (Bulwell, Arnold, Bestwood) it avoids the slow centre.</p>
        <p class="small"><b>A catch:</b> routes end at different central stands, with no bus link between them. From Clifton Library, Victoria Centre <b>W1</b> is 24 stops (23 min) via Queens Drive, but <b>J1</b> is 43 stops (39 min), round the ring road. On foot it's a couple of minutes: the walking layer is next.</p>
      </div>
      <div class="card navy" data-step="5">
        <p>With no waiting time it counts as fast as a corridor with a bus every minute, though it has only <b>65 buses a day</b>.</p>
        <p class="small" style="color:#C9CED9">Slide 4's map labels “Outer ring road (A6514)”. Sources: legislation.gov.uk (2003 order), OpenStreetMap.</p>
      </div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note three. Where is the ring road? More context, please.

**George:** [1] It's the A6514, Nottingham's outer ring road, about 3 to 4 kilometres from the centre. It starts at the A52 near the Queen's Medical Centre in the west. It runs north along Middleton Boulevard and Western Boulevard, then east along Valley Road towards the A60, Mansfield Road. It lets you go between suburbs without passing through the city centre. On the map it's the dark arc to the north-west and north of the centre.

**George:** [2] Here are the top stops by betweenness, by travel time. Western Boulevard at Bluecoat School scores 0.255, with 65 buses a day, 3.2 kilometres out. Then Valley Road at Edwards Lane, 0.224, and Western Boulevard at Chalfont Drive, 0.223. Five more ring-road stops score between 0.215 and 0.222. Then Trent Bridge, at 0.188, and The Crown on Western Boulevard, at 0.186. All but Trent Bridge are 2.8 to 3.9 kilometres out, on or beside the north-west arc of the ring road.

**Emma:** [3] Which buses actually run along it?

**George:** [3] At Western Boulevard, Bluecoat School, the 65 buses a day are routes 53, 54, 55, A2 and 53B: 30, 14, 13, 7 and 1 of them a day. These run along the ring road. Busier routes cross it: route 28, the pink line, makes 191 of the 249 calls at The Crown's two poles.

**Emma:** [4] So why does it carry so many shortest paths?

**George:** [4] Take a journey from the south-west, say Clifton or Beeston, to the north: Bulwell, Arnold or Bestwood. The ring road avoids the slow centre, with its many stops.

**George:** [4] There's also a catch in the bus-only graph. Routes end at different city-centre stands, and stands with different names, like Victoria Centre J1 and W1, are different stops with no bus link between them. From Clifton Library, Victoria Centre W1 is 24 stops, 23 minutes, straight in via Queens Drive. But J1 is 43 stops, 39 minutes, because the quickest bus-only path goes round the ring road. In real life you'd walk between the stands in a couple of minutes. That's why the walking layer comes next.

**George:** [5] And with no waiting time, the ring road counts as just as fast as a corridor with a bus every minute, though it has only 65 buses a day: about one every half hour each way. In the deck, slide four's map labels the outer ring road, A6514, and the text says Western Boulevard is on the ring road, 3 kilometres north-west of the centre. The sources for the road are a 2003 legislation order and OpenStreetMap, both linked in the answers sheet.

## Note 4 · The maths behind the betweenness formula
eyebrow: Note 4 · Slide 4

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 4</div>
  <div class="q">“Maths behind the formula on slide 3” (betweenness, now slide 4)</div>
</div>
<div class="cols c50">
  <div class="stack">
    <div class="card" data-step="1">
      <h3>The share of quickest journeys through a stop</h3>
      <div class="eq-big">$$b(v)=\frac{1}{\binom{n-1}{2}}\sum_{\substack{s\lt t\\ s,t\neq v}}\frac{\sigma_{st}(v)}{\sigma_{st}}$$</div>
      <p class="small">Freeman (1977).</p>
    </div>
    <div class="card" data-step="2">
      <h3>Step by step</h3>
      <ol class="small" style="margin-left:30px">
        <li><b>Pick a pair</b> $s,t$, neither of them $v$.</li>
        <li>$\sigma_{st}$ = number of shortest paths from $s$ to $t$; $\sigma_{st}(v)$ = how many pass through $v$.</li>
        <li>The ratio is $v$'s share of that pair: two equally short routes, one via $v$, give $\tfrac12$. With minutes, ties are rare, so it is almost always 0 or 1.</li>
        <li><b>Add up</b> over the $\binom{n-1}{2}$ pairs that don't include $v$.</li>
        <li><b>Divide</b> by that number: each pair adds at most 1, so $0\le b(v)\le 1$, and different sizes can be compared.</li>
      </ol>
    </div>
  </div>
  <div class="swap">
    <div class="stack" data-step="3-4">
      <div class="card" data-step="3">
        <h3>Toy example (on slide 4)</h3>
        <svg width="770" height="110" viewBox="0 0 770 110">
          <line x1="60" y1="55" x2="710" y2="55" stroke="#DDD8CC" stroke-width="10"/>
          <g font-size="26" font-weight="700" text-anchor="middle">
            <circle cx="60" cy="55" r="30" fill="#14213D"/><text x="60" y="64" fill="#F2EFE8">A</text>
            <circle cx="222" cy="55" r="30" fill="#14213D"/><text x="222" y="64" fill="#F2EFE8">B</text>
            <circle cx="385" cy="55" r="34" fill="#EB6834"/><text x="385" y="64" fill="#FCFCFA">C</text>
            <circle cx="547" cy="55" r="30" fill="#14213D"/><text x="547" y="64" fill="#F2EFE8">D</text>
            <circle cx="710" cy="55" r="30" fill="#14213D"/><text x="710" y="64" fill="#F2EFE8">E</text>
          </g>
        </svg>
        <p class="small">Pairs not involving C: AB, AD, AE, BD, BE, DE: $\binom42=6$. C lies on A–D, A–E, B–D, B–E: 4 of them.</p>
        <p class="eq-big">$$b(C)=\tfrac46,\qquad b(A)=b(E)=0 .$$</p>
      </div>
      <div class="card" data-step="4">
        <h3>In Nottingham</h3>
        <p class="small">$n=1{,}964$, so $\binom{1963}{2}=1{,}925{,}703$ pairs of other stops. Western Blvd's $b=0.255$: the quickest journeys of about <b>491,000</b> pairs pass through it. <b>155</b> stops have $b=0$; a stop with one neighbour always does, since a path through it would arrive and leave by the same link.</p>
      </div>
    </div>
    <div class="stack" data-step="5">
      <div class="card" data-step="5">
        <h3>How it is computed</h3>
        <p>A shortest-path search (Dijkstra's algorithm, by minutes) from every stop, then the shares are added up backwards along each search tree: <b>Brandes's algorithm</b>. Time of order $nm+n^2\log n$, instead of $n^3$ for checking every pair separately.</p>
        <p class="small" style="margin-top:8px">Brandes, U. (2001) ‘A faster algorithm for betweenness centrality’, <i>Journal of Mathematical Sociology</i>, 25(2), 163–177. Checked online; not on the slides. <b>Check it yourself before using it.</b></p>
      </div>
      <div class="card navy">
        <p>In the deck: slide 4 has the formula in LaTeX, a line defining each symbol and the toy example, and cites Freeman (1977) for the idea.</p>
      </div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note four: the maths behind the betweenness formula, which is now on slide four.

**George:** [1] Betweenness is the share of all quickest journeys between other stops that pass through a stop. The formula is Freeman's, from 1977. b of v equals one over n minus one choose two, times the sum over pairs s and t, neither of them v, of sigma s t of v, over sigma s t.

**George:** [2] Step by step. Pick a pair of stops, s and t, neither of them v. Sigma s t is the number of shortest paths from s to t, and sigma s t of v is how many of them pass through v. So the ratio is v's share of that pair. If there are two equally short routes and one passes v, v gets a half. With weights in minutes, ties are rare, so the share is almost always nought or one.

**George:** [2] Then add up over all the pairs. There are n minus one choose two pairs that don't include v. Dividing by that number puts b of v between nought and one, because each pair adds at most one. So stops, and networks, of different sizes can be compared.

**George:** [3] A toy example: the one on slide four. Five stops on a road: A, B, C, D and E. The pairs not involving C are A B, A D, A E, B D, B E and D E: four choose two, which is six pairs. C lies on the paths from A to D, A to E, B to D and B to E: four of them. So b of C is four over six. An end stop, A or E, lies on no path between two others, so its betweenness is nought.

**George:** [4] In Nottingham, n is 1,964, so there are 1,963 choose two pairs of other stops: 1,925,703. Western Boulevard's 0.255 means the quickest journeys of about 491,000 of those pairs pass through it. And 155 stops have a betweenness of nought: no quickest journey between two other stops passes through them. A stop with one neighbour always scores nought, because a path through it would have to arrive and leave by the same link.

**Emma:** [5] And how is it actually computed?

**George:** [5] The software runs a shortest-path search, Dijkstra's algorithm by minutes, from every stop. It then adds up the shares backwards along each search tree. That's Brandes's algorithm. It takes time of order n m plus n squared log n, instead of the n cubed of checking every pair separately.

**George:** [5] If you want to cite it: Brandes, 2001, in the Journal of Mathematical Sociology. I checked those details online, but it isn't on the slides, and you should check it yourself before using it. In the deck, slide four has the formula, a line defining each symbol, and the toy example, and it cites Freeman for the idea.

## Note 5 · Stub matching and edge swaps, in full
eyebrow: Note 5 · Slide 6 and backup 12

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 5</div>
  <div class="q">“A lot more explaining on configuration model stub matching and edge swaps”</div>
</div>
<div class="swap">
  <div class="cols c50" data-step="1-2">
    <div class="card" data-step="1">
      <h3>Short answer: every stop keeps its own degree</h3>
      <p><b>Stub matching</b> is the textbook model, with exact theory; it can make loops and double links, so those tries are thrown away.</p>
      <p><b>Edge swaps</b> always give a simple graph; run long enough, every simple graph with these degrees comes up equally often.</p>
      <div style="display:flex;gap:14px;margin-top:12px">
        <img src="../../deck/assets/rg_stubs.png" style="width:48%;border:2px solid #DDD8CC;border-radius:12px">
        <img src="../../deck/assets/rg_swaps.png" style="width:48%;border:2px solid #DDD8CC;border-radius:12px">
      </div>
    </div>
    <div class="card" data-step="2">
      <h3>Stub matching, step by step</h3>
      <ol class="small">
        <li>Cut every link in half: each half is a <i>stub</i>. Stop $v$ gets $k_v$ stubs; $2m=4{,}948$ in all.</li>
        <li>Pair the stubs uniformly at random. There are $(2m-1)(2m-3)\cdots3\cdot1$ pairings: the first stub has $2m-1$ possible partners, the next unpaired stub $2m-3$, and so on.</li>
        <li>Each pair becomes a link. Every stop still has exactly $k_v$ link ends, so <b>every degree is kept</b>.</li>
        <li>The catch: two stubs of one stop can pair up (a <b>self-loop</b>), or two stops can be joined twice (a <b>double link</b>). A bus network has neither.</li>
        <li>The fix: if the result is not simple, throw it away and redo.</li>
      </ol>
    </div>
  </div>
  <div class="cols c55" data-step="3-3">
    <div class="card" data-step="3">
      <h3>Proof: after rejection, every simple graph is equally likely</h3>
      <ul>
        <li>Fix a simple graph $G$ with the right degrees.</li>
        <li>A pairing gives $G$ exactly when, at every stop $v$, its $k_v$ stubs are handed out one each to its $k_v$ links: $k_v!$ ways at $v$, chosen separately at each stop.</li>
        <li>Different choices give different pairings, because $G$ has no loops or double links: every link at $v$ goes to a different neighbour.</li>
        <li>So exactly $\prod_v k_v!$ pairings give $G$: the <b>same number for every simple $G$</b>.</li>
        <li>All pairings are equally likely, so all simple graphs are too. $\blacksquare$</li>
      </ul>
    </div>
    <div class="card navy" data-step="3">
      <h3>In Nottingham</h3>
      <p>In 20,000 tries, <b>16.1%</b> were simple.</p>
      <p>The theory says <b>15.9%</b> (note 7).</p>
    </div>
  </div>
  <div class="cols c50" data-step="4-5">
    <div class="card" data-step="4">
      <h3>Edge swaps, step by step</h3>
      <ol class="small">
        <li>Start from the real network.</li>
        <li>Pick two links at random, $a$–$b$ and $c$–$d$.</li>
        <li>Rewire them to $a$–$d$ and $c$–$b$:
          <div class="eq-big">$$\{a,b\},\{c,d\}\;\longrightarrow\;\{a,d\},\{c,b\}$$</div>
          Each of $a,b,c,d$ loses one link and gains one, so <b>every degree is kept</b>.</li>
        <li>If the new links would make a loop or a double link, don't make the swap.</li>
        <li>Repeat: 10 swaps per link, so <b>24,740 swaps</b> per sample, for 10 samples.</li>
      </ol>
    </div>
    <div class="card" data-step="5">
      <h3>Proof that the swaps end up uniform</h3>
      <p>Each swap is one step of a <b>Markov chain</b>. Its states are the simple graphs with Nottingham's degrees: a finite set.</p>
      <p style="margin-top:10px"><b>Convergence theorem</b> (Norris 1997, Theorem 1.8.3): if a finite chain is <i>irreducible</i> and <i>aperiodic</i>, then from any start the chance of being in each state tends to the stationary distribution.</p>
      <p style="margin-top:10px">So three facts are needed:</p>
      <ol class="small"><li>the uniform distribution is stationary;</li><li>the chain is aperiodic;</li><li>the chain is irreducible.</li></ol>
    </div>
  </div>
  <div class="cols c50" data-step="6-7">
    <div class="card" data-step="6">
      <h3>1. The uniform distribution is stationary</h3>
      <ul class="small">
        <li>If a swap turns $G$ into $G'$, the swap back turns $G'$ into $G$.</li>
        <li>Both graphs have the same $m$ links, so the two swaps are proposed with the same chance: $P(G\to G')=P(G'\to G)$.</li>
        <li>With $\pi(G)=1/N$ for all $N$ graphs:</li>
      </ul>
      <div class="eq-big">$$\sum_G \pi(G)\,P(G\to G')=\frac1N\sum_G P(G'\to G)=\frac1N=\pi(G').$$</div>
    </div>
    <div class="card" data-step="7">
      <h3>2. The chain is aperiodic</h3>
      <p class="small">It can return to any graph in 2 steps and in 3 steps, and $\gcd(2,3)=1$.</p>
      <ul class="small">
        <li><b>2 steps:</b> a swap, then the swap back.</li>
        <li><b>3 steps:</b> take links $a$–$b$ and $c$–$d$ with no other links among $a,b,c,d$. The three ways of pairing them up follow each other in a cycle:</li>
      </ul>
      <div class="eq-big">$$\{ab,cd\}\to\{ad,cb\}\to\{ac,bd\}\to\{ab,cd\}$$</div>
      <p class="small">Every graph has such a pair: $a$, $b$ and their neighbours number at most 22 (the largest degree is 10), so their links number at most $22\times10=220$, leaving plenty of the 2,474 links for $c$–$d$.</p>
    </div>
  </div>
  <div class="card" data-step="8-8">
    <h3>3. The chain is irreducible: swaps can turn any simple graph with these degrees into any other</h3>
    <div class="cols c50" style="height:auto;gap:40px">
      <div class="small">
        <p>Order the stops by degree, largest first (ties by a fixed rule). Let $v$ be the first stop and $S$ the $k_v$ stops after it.</p>
        <p style="margin-top:8px"><b>From any $G$, swaps can make $v$'s neighbours exactly $S$.</b> If they aren't yet, pick $u$ joined to $v$ but not in $S$, and $w$ in $S$ but not joined to $v$. Then $k_w\ge k_u$, since $w$ comes earlier.</p>
        <p style="margin-top:8px"><b>Claim:</b> some $x\ne u$ is joined to $w$ but not to $u$. If not, every neighbour of $w$ other than $u$ is a neighbour of $u$; $u$ is also joined to $v$, which is not a neighbour of $w$. If $u$ and $w$ are joined, $k_u\ge(k_w-1)+1+1$; if not, $k_u\ge k_w+1$. Either way $k_u\gt k_w$: a contradiction.</p>
      </div>
      <div class="small">
        <p><b>Swap</b> $\{v,u\},\{w,x\}\to\{v,w\},\{u,x\}$: no loop ($v\ne w$, $u\ne x$), no double link ($v,w$ and $u,x$ were not joined). $v$ now has one more neighbour in $S$; repeat until its neighbours are exactly $S$.</p>
        <p style="margin-top:8px"><b>Now set $v$ aside.</b> The rest is a simple graph whose degrees are fixed by the original degrees alone (each stop in $S$ has lost one). By the same argument on fewer stops (induction), swaps that don't touch $v$ turn it into one fixed graph.</p>
        <p style="margin-top:8px">So every $G$ can be swapped into the same $G^*$, and a swap can always be undone by a swap: $G\to G^*\to H$. $\blacksquare$</p>
        <p style="margin-top:8px" class="muted">The idea behind the Havel–Hakimi test for degree sequences.</p>
      </div>
    </div>
  </div>
  <div class="cols c50" data-step="9-9">
    <div class="card" data-step="9">
      <h3>A fine point about the software (proved)</h3>
      <p class="small">networkx's <code>double_edge_swap</code> counts only the swaps that go ahead: a step is never “stay where you are”. Such a chain favours each graph $G$ in proportion to $1-r(G)$, its chance of a successful swap.</p>
      <p class="small" style="margin-top:8px"><b>Proof:</b> its steps are $Q(G,G')=P(G\to G')/(1-r(G))$. With $w(G)=1-r(G)$,</p>
      <div>$$w(G)\,Q(G,G')=P(G\to G')$$</div>
      <div>$$=P(G'\to G)=w(G')\,Q(G',G),$$</div>
      <p class="small">and summing over $G$ shows $w$ is stationary.</p>
    </div>
    <div class="card" data-step="9">
      <h3>Counting the failed proposals</h3>
      <p class="small">Two links sharing a stop: depends only on the degrees,</p>
      <div>$$\frac{2\left(2\sum k^2-\sum k\right)}{(2m)^2}=0.0019 .$$</div>
      <p class="small">Would make a double link: at most</p>
      <div>$$\frac{2\sum k(k-1)^2}{(2m)^2}=0.0022 ,$$</div>
      <p class="small">counting paths of three links through the two chosen links, with $xy\le(x^2+y^2)/2$.</p>
      <p style="margin-top:8px">So $0.0019\le r(G)\le0.0041$ for <b>every</b> graph: none is favoured by more than <span class="hl">0.22%</span>. For the real network, $r=0.0033$.</p>
      <p class="small" style="margin-top:6px">Counting failed swaps as “stay” steps would make it exactly uniform.</p>
    </div>
  </div>
  <div class="cols c50" data-step="10">
    <div class="card" data-step="10">
      <h3>How many swaps is enough?</h3>
      <p class="small">No exact answer for this graph, so two checks.</p>
      <p class="small" style="margin-top:8px"><b>Estimate.</b> A swap picks 2 of the $m$ links, so a link survives $t$ swaps per link with chance about</p>
      <div class="eq-big">$$\left(1-\tfrac2m\right)^{tm}\le e^{-2t},\qquad t=10:\ e^{-20}\approx2\times10^{-9}.$$</div>
      <p class="small">Measured: <b>14.0%</b> of the original links are left after one swap per link, against $e^{-2}=13.5\%$.</p>
      <p class="small" style="margin-top:8px">The swap samples agree with the exact stub-matching samples: mean path <b>10.80 against 10.77</b>, diameter <b>25.5 against 24.0</b>.</p>
    </div>
    <div class="stack">
      <div class="card" data-step="10">
        <h3>Why both models?</h3>
        <p class="small">They check each other, so the comparison doesn't depend on how the random graphs were made. In P-space (stops joined when one route serves both) only swaps work: there $\nu=143.5$, so stub matching essentially never gives a simple graph, $P\approx10^{-2{,}268}$ (backup 19).</p>
      </div>
      <div class="card navy" data-step="10">
        <p>In the deck: slide 6 has a picture of each model, the formulas and these steps, and cites Fosdick et al. (2018) for the methods. Backup 12 has the loop counts.</p>
      </div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note five: a lot more explaining on the configuration model, stub matching and edge swaps.

**George:** [1] Both build random graphs in which every stop keeps its own degree. Stub matching is the textbook model, with exact theory. But it can make loops and double links, so those tries are thrown away. Edge swaps always give a simple graph, and, run long enough, every simple graph with these degrees comes up equally often. Both facts are proved in this chapter.

**George:** [2] Stub matching, step by step. First, cut every link in half. Each half is a stub. Stop v gets k v stubs, and there are two m of them in all: 4,948.

**George:** [2] Second, pair the stubs up uniformly at random. There are two m minus one, times two m minus three, and so on down to one, possible pairings. That's because the first stub has two m minus one possible partners, then the next unpaired stub has two m minus three, and so on.

**George:** [2] Third, each pair becomes a link. Every stop still has exactly k v link ends, so every degree is kept. Fourth, the catch. Two stubs of the same stop can pair up, giving a self-loop, or two stops can be joined twice, giving a double link. A bus network has neither. Fifth, the fix: if the result isn't simple, throw it away and redo.

**Emma:** [3] And why does throwing them away still give a fair sample?

**George:** [3] Here's the proof that, after rejection, every simple graph with these degrees is equally likely. Fix a simple graph G with the right degrees. A pairing gives G exactly when, at every stop v, its k v stubs are handed out one each to its k v links. There are k v factorial ways to do that at v, chosen separately at each stop.

**George:** [3] Different choices give different pairings, because G has no loops or double links: every link at v goes to a different neighbour. So exactly the product of the k v factorials pairings give G. And that number is the same for every simple G. All pairings are equally likely, so all simple graphs are too. In Nottingham, in 20,000 tries, 16.1% were simple, and the theory in note seven says 15.9%.

**George:** [4] Now edge swaps, step by step. Start from the real network. Pick two links at random: a to b, and c to d. Rewire them to a to d, and c to b. Each of a, b, c and d loses one link and gains one, so every degree is kept. If the new links would make a loop or a double link, don't make the swap. Then repeat. I did 10 swaps per link, so 24,740 swaps per sample, for 10 samples.

**George:** [5] Why do the swaps end up uniform? Treat each swap as one step of a Markov chain. Its states are the simple graphs with Nottingham's degrees, which is a finite set. The convergence theorem, from Norris's book on Markov chains, theorem 1.8.3, says this. If a finite chain is irreducible and aperiodic, then from any start, the chance of being in each state tends to the chain's stationary distribution. So we need three facts: the uniform distribution is stationary, the chain is aperiodic, and the chain is irreducible.

**George:** [6] Fact one: the uniform distribution is stationary. If a swap turns G into G dash, the swap back turns G dash into G. Both graphs have the same m links, so the two swaps are proposed with the same chance. So the probability of going from G to G dash equals the probability of going back.

**George:** [6] Now put probability one over N on each of the N graphs. The chance of being at G dash after one step is the sum over G of one over N, times the chance of going from G to G dash. By the symmetry, that's one over N times the sum of the chances of going from G dash to anywhere, which is one. So it's one over N again: the uniform distribution stays uniform.

**George:** [7] Fact two: the chain is aperiodic. It can return to any graph in two steps and in three steps, and the greatest common divisor of two and three is one. Two steps is easy: a swap, then the swap back.

**George:** [7] For three steps, take two links, a to b and c to d, with no other links among a, b, c and d. There are three ways of pairing up those four stops, and swaps take them round in a cycle: a b and c d, then a d and c b, then a c and b d, and back to a b and c d.

**George:** [7] Every graph has such a pair of links. The stops a and b and their neighbours number at most 22, because the largest degree is 10, so their links number at most 220. That leaves plenty of the 2,474 links to choose c to d from.

**George:** [8] Fact three: the chain is irreducible. Swaps can turn any simple graph with these degrees into any other. Order the stops by degree, largest first, breaking ties by a fixed rule. Let v be the first stop, and S the k v stops after it in the order. The first claim is that, from any G, swaps can make v's neighbours exactly S.

**George:** [8] If they aren't yet, pick a stop u that's joined to v but not in S, and a stop w that's in S but not joined to v. Then k w is at least k u, because w comes earlier in the order. Now, there must be a stop x, other than u, that's joined to w but not to u.

**George:** [8] Why? Suppose not. Then every neighbour of w, apart from u, is also a neighbour of u. And u is joined to v as well, which is not a neighbour of w. If u and w are joined, u's neighbours include w too, so k u is at least k w minus one, plus one, plus one. If they're not joined, k u is at least k w plus one. Either way k u is bigger than k w, which contradicts k w being at least k u.

**George:** [8] So swap v u and w x for v w and u x. There's no loop, since v isn't w and u isn't x. And there's no double link, since v and w, and u and x, were not joined before. Now v has one more neighbour in S. Repeat until its neighbours are exactly S.

**George:** [8] Then set v aside. The rest is a simple graph whose degrees are fixed by the original degrees alone, because each stop in S has lost one. By the same argument on fewer stops, which is induction, swaps that don't touch v turn it into one fixed graph. So every graph can be swapped into the same graph, G star. And a swap can always be undone by a swap, so for any two graphs, G goes to G star and on to H. That's the idea behind the Havel–Hakimi test for degree sequences.

**Emma:** [9] There's a fine point about the software, too.

**George:** [9] Yes, and it's proved. Networkx's double edge swap counts only the swaps that go ahead, so a step is never "stay where you are". Such a chain favours each graph G in proportion to one minus r of G, where r of G is the chance that a proposed swap fails.

**George:** [9] Proof: its steps have probability P of G to G dash, divided by one minus r of G. Put weight one minus r of G on each graph. Then weight times step probability is just P of G to G dash, which equals P of G dash to G, the same thing the other way round. Summing over G shows those weights are stationary.

**George:** [9] Now count the failed proposals. The ones where the two links share a stop depend only on the degrees: they give 0.0019. The ones that would make a double link add at most 0.0022. That bound counts the paths of three links through the two chosen links, using x y at most x squared plus y squared, over two. So r is between 0.0019 and 0.0041 for every simple graph with these degrees, and no graph is favoured by more than 0.22%. For the real network r is 0.0033. And counting failed swaps as "stay" steps would make it exactly uniform.

**Emma:** [10] How many swaps is enough?

**George:** [10] There's no exact answer for this graph, so there are two checks. First, an estimate. A swap picks two of the m links, so a link survives t swaps per link with chance about one minus two over m, to the power t m, which is at most e to the minus two t. At t equals 10 that's e to the minus 20: about 2 times 10 to the minus 9. Measured: 14% of the original links are left after one swap per link, against e to the minus two, 13.5%.

**George:** [10] Second, the swap samples agree with the exact stub-matching samples: mean path 10.80 against 10.77, and diameter 25.5 against 24.0.

**George:** [10] Why use both models? They check each other, so the comparison doesn't depend on how the random graphs were made. And in P-space, where stops are joined when one route serves both, only swaps work. There nu is 143.5, so stub matching essentially never gives a simple graph: the chance is about 10 to the minus 2,268. That's backup nineteen. In the deck, slide six has a picture of each model, the formulas and these steps, and cites Fosdick and colleagues, 2018, for the methods. Backup twelve has the loop counts.

## Note 6 · Erdős–Rényi: mean degree and degree distribution
eyebrow: Note 6 · Slides 3 and 6

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 6</div>
  <div class="q">“Erdős–Rényi: how does mean degree stay the same, and how does the degree distribution look for that graph”</div>
</div>
<div class="swap">
  <div class="cols c45" data-step="1-3">
    <div class="stack">
      <div class="card" data-step="1">
        <h3>Short answer</h3>
        <p>In G(n, m) the number of links is <b>fixed</b> at $m=2{,}474$, so the degrees always add up to $2m$: the mean is exactly $2m/n=2.52$ in <b>every</b> sample, not just on average.</p>
        <p>One stop's degree is almost exactly <b>Poisson with mean 2.52</b>: bell-shaped around 2, with 8% of stops having no links at all.</p>
      </div>
      <div class="figure" data-step="1"><img src="../../deck/assets/rg_er.png" style="height:300px"><div class="cap">G(n, m): every graph with n stops and m links equally likely.</div></div>
    </div>
    <div class="stack">
      <div class="card" data-step="2">
        <h3>Proof: why the mean is fixed</h3>
        <p><b>The handshake lemma.</b> Every link has two ends, and adding up the degrees counts every end once:</p>
        <div class="eq-big">$$\sum_v k_v=2m .$$</div>
        <p>G(n, m) chooses exactly $m=2{,}474$ of the $\binom n2$ pairs, so $\sum_v k_v=4{,}948$ in every sample:</p>
        <div class="eq-big">$$\langle k\rangle=\frac{2m}{n}=\frac{4948}{1964}=2.519\ \text{exactly}.$$</div>
      </div>
      <div class="card" data-step="3">
        <h3>The other version, G(n, p)</h3>
        <p class="small">Each pair is a link with chance $p$, independently, so $m$ itself is random: the mean degree is 2.52 only on average, varying a little between samples. Using G(n, m) gives the random graphs exactly as many links as Nottingham, so any difference comes from <b>where</b> the links go.</p>
      </div>
    </div>
  </div>
  <div class="stack" data-step="4">
    <div class="card" data-step="4">
      <h3>The shape of the distribution</h3>
      <p class="small">In G(n, p) a stop is linked to each of the other $n-1=1{,}963$ stops with chance $p=m/\binom n2=0.00128$, so its degree is Binomial$(n-1,p)$. In G(n, m) it is hypergeometric: how many of the $m$ chosen pairs fall among the stop's $n-1$ pairs. Both are within 0.0003 of the Poisson with $\lambda=2.52$ (note 23).</p>
      <table style="margin-top:10px">
        <tr><th>Neighbours $k$</th><th class="num">0</th><th class="num">1</th><th class="num">2</th><th class="num">3</th><th class="num">4</th><th class="num">5</th><th class="num">6</th><th class="num">7+</th></tr>
        <tr><td>Random graph (Poisson 2.52)</td><td class="num">8.1%</td><td class="num">20.3%</td><td class="num">25.6%</td><td class="num">21.5%</td><td class="num">13.5%</td><td class="num">6.8%</td><td class="num">2.9%</td><td class="num">1.5%</td></tr>
        <tr class="strong"><td>Nottingham</td><td class="num">0%</td><td class="num">0.6%</td><td class="num">67.4%</td><td class="num">18.7%</td><td class="num">9.6%</td><td class="num">1.8%</td><td class="num">1.0%</td><td class="num">0.9%</td></tr>
      </table>
    </div>
    <div class="cols c50" style="height:auto">
      <div class="card" data-step="5">
        <h3>Same mean, much smaller variance</h3>
        <p class="small">A Poisson distribution has variance equal to its mean, 2.52. Nottingham has the same mean but variance <b>0.94</b>: variance/mean $=0.37$ (the <i>index of dispersion</i>), far below the Poisson's 1. The real degrees are <b>under-dispersed</b>, squeezed onto 2, because a bus stop sits on a road, with one stop before it and one after.</p>
      </div>
      <div class="card" data-step="5">
        <h3>About 158 stops with no links</h3>
        <p class="small"><b>Proof:</b> each stop has no links with chance $(1-p)^{n-1}=0.080$. Adding up over the $n$ stops (linearity of expectation):</p>
        <div class="eq-big">$$1964\times0.080=158 .$$</div>
        <p class="small">In the deck: slide 3's chart (real against Poisson) and slide 6's first column.</p>
      </div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note six. Erdős–Rényi: how does the mean degree stay the same, and what does the degree distribution look like for that graph?

**George:** [1] In G n m the number of links is fixed at m equals 2,474. So the degrees always add up to two m, and the mean is exactly two m over n, 2.52, in every sample, not just on average. One stop's degree is almost exactly Poisson, with mean 2.52. It's bell-shaped around two, and 8% of stops have no links at all.

**George:** [2] The proof that the mean is fixed starts with the handshake lemma. Every link has two ends, and adding up the degrees counts every end once, so the sum of the degrees is two m. In G n m you choose exactly 2,474 of the n choose two possible pairs, so the degrees add up to 4,948 in every sample. Hence the mean degree is 4,948 over 1,964, which is 2.519, exactly.

**George:** [3] In the other version, G n p, each pair is a link with chance p, independently, so m itself is random. The mean degree is then 2.52 only on average, and it varies a little from sample to sample. Using G n m means the random graphs have exactly as many links as Nottingham, so any difference comes from where the links go.

**Emma:** [4] And the shape of the distribution?

**George:** [4] In G n p, a stop is linked to each of the other 1,963 stops with chance p, which is m over n choose two: 0.00128. So its degree is binomial, with n minus one trials and chance p. In G n m it's hypergeometric: how many of the m chosen pairs fall among the stop's n minus one pairs. Both are within 0.0003 of the Poisson with mean 2.52, which is note twenty-three.

**George:** [4] The table shows it. The random graph has 8.1% of stops with no neighbours, 20.3% with one, 25.6% with two, 21.5% with three, and a tail beyond. Nottingham has none with no neighbours, 0.6% with one, and 67.4% with exactly two.

**George:** [5] Here's a good extra point. A Poisson distribution has variance equal to its mean, here 2.52. Nottingham's degrees have the same mean, 2.52, but variance only 0.94. The ratio of variance to mean, 0.37, is called the index of dispersion, and it's far below the Poisson's one. So the real degrees are under-dispersed: squeezed onto two, because a bus stop sits on a road, with one stop before it and one after.

**George:** [5] The random graph spreads the same links much more unevenly. It has about 158 stops with no links at all. Proof: each stop has no links with chance one minus p, to the power n minus one, which is 0.080. Adding up over the n stops, by linearity of expectation, gives 1,964 times 0.080: 158. In the deck, this is slide three's chart, real against Poisson, and slide six's first column.

## Note 7 · ν and the maths behind it
eyebrow: Note 7 · Slide 6 and backup 12

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 7</div>
  <div class="q">“More explanation on ν and the maths behind it”</div>
</div>
<div class="swap">
  <div class="cols c45" data-step="1-2">
    <div class="card navy" data-step="1">
      <h3>Short answer</h3>
      <p>Arrive at a stop by following a random link. $\nu$ is the average number of <b>other</b> links that stop has: how many new stops one more step reaches.</p>
      <p class="big" style="color:#F4A06B;margin-top:16px">$\nu=1.89$</p>
    </div>
    <div class="card" data-step="2">
      <h3>1. A link is more likely to lead to a busy junction</h3>
      <div class="eq-big">$$P(\text{arrive at a stop with }k\text{ links})=\frac{k\,p_k}{\langle k\rangle}.$$</div>
      <p><b>Proof.</b> There are $2m$ link ends. The $n\,p_k$ stops with $k$ links own $k\,n\,p_k$ of them. So a random link end belongs to such a stop with chance</p>
      <div class="eq-big">$$\frac{k\,n\,p_k}{2m}=\frac{k\,p_k}{\langle k\rangle},\qquad\text{since }2m=n\langle k\rangle .$$</div>
    </div>
  </div>
  <div class="cols c50" data-step="3-4">
    <div class="card" data-step="3">
      <h3>2. The stop you arrive at has a bigger degree</h3>
      <div class="eq-big">$$\sum_k k\cdot\frac{k\,p_k}{\langle k\rangle}=\frac{\langle k^2\rangle}{\langle k\rangle}=\frac{14312}{4948}=2.89$$</div>
      <p>Bigger than the mean degree, 2.52: the <b>friendship paradox</b>. It can never be smaller, because</p>
      <div>$$\frac{\langle k^2\rangle}{\langle k\rangle}-\langle k\rangle=\frac{\langle k^2\rangle-\langle k\rangle^2}{\langle k\rangle}=\frac{\operatorname{Var}(k)}{\langle k\rangle}\ge0 .$$</div>
      <p class="small">Here that is $0.94/2.52=0.37$.</p>
    </div>
    <div class="card" data-step="4">
      <h3>3. One of those links is the one you came in on</h3>
      <p>So the number of <b>onward</b> links is one less:</p>
      <div class="eq-big">$$\nu=\frac{\langle k^2\rangle}{\langle k\rangle}-1=\frac{\sum_v k_v(k_v-1)}{\sum_v k_v}=\frac{9364}{4948}=1.89 .$$</div>
    </div>
  </div>
  <div class="cols c50" data-step="5-5">
    <div class="card" data-step="5">
      <h3>Why it matters: the branching factor</h3>
      <p>Each step outwards multiplies the frontier by about $\nu$.</p>
      <p class="small" style="margin-top:8px"><b>Estimate:</b> in a random graph with these degrees, about $\langle k\rangle\nu^{d-1}$ stops are exactly $d$ links away. For $d=10$ that is about <b>784</b>, and about <b>1,660</b> stops (85%) are within 10 links.</p>
      <p class="small" style="margin-top:8px">From Victoria Centre W1 the real network reaches only <b>244</b> stops within 10 links, and 1,835 within 40. That is geography.</p>
    </div>
    <div class="card" data-step="5">
      <h3>The giant component</h3>
      <p>For a random graph with given degrees, a giant connected piece exists when $\nu\gt1$, and not when $\nu\lt1$ (Molloy and Reed 1995).</p>
      <p style="margin-top:8px">Here $\nu=1.89$.</p>
    </div>
  </div>
  <div class="cols c50" data-step="6-7">
    <div class="card" data-step="6">
      <h3>ν sets the loop counts of stub matching</h3>
      <div>$$\mathbb E[\text{self-loops}]=\sum_v\frac{\binom{k_v}{2}}{2m-1}=0.946\approx\frac\nu2$$</div>
      <p><b>Proof.</b> In a uniform pairing, a given stub's partner is equally likely to be any of the other $2m-1$ stubs, by symmetry. So each of the $\binom{k_v}2$ pairs of $v$'s own stubs is matched with chance $1/(2m-1)$. Add up the chances: linearity of expectation.</p>
    </div>
    <div class="card" data-step="7">
      <h3>Double links</h3>
      <div>$$\mathbb E[\text{double links}]=\sum_{u\lt v}\frac{2\binom{k_u}{2}\binom{k_v}{2}}{(2m-1)(2m-3)}$$</div>
      <div>$$=0.895\approx\frac{\nu^2}4$$</div>
      <p class="small"><b>Proof.</b> Two stubs of $u$ ($\binom{k_u}2$ ways), two of $v$ ($\binom{k_v}2$ ways), and 2 ways to pair them. Two given pairs are both matched with chance $\frac1{2m-1}\cdot\frac1{2m-3}$: given the first pair, the other $2m-2$ stubs are again a uniform pairing. Then linearity again.</p>
      <p class="small" style="margin-top:6px"><b>The approximations:</b> $\sum_{u\lt v}\binom{k_u}2\binom{k_v}2\approx\frac12\big(\sum_v\binom{k_v}2\big)^2$ and $(2m-1)(2m-3)\approx(2m)^2$ give $\nu/2$ and $\nu^2/4$.</p>
    </div>
  </div>
  <div class="cols c50" data-step="8">
    <div class="stack">
      <div class="card" data-step="8">
        <h3>Cited: both counts are Poisson</h3>
        <p>For large $n$, the numbers of self-loops and double links are Poisson, and independent (van der Hofstad 2017, ch. 7). So</p>
        <div class="eq-big">$$P(\text{simple})\approx e^{-\nu/2-\nu^2/4}=e^{-0.946-0.895}=0.159 .$$</div>
        <p class="small">In 20,000 runs: 0.942 loops and 0.889 double links on average, and 16.1% simple. The simulated variances (0.943 and 0.887) are close to the means, as a Poisson count's should be.</p>
      </div>
      <div class="card navy" data-step="8"><p class="small" style="color:#F2EFE8">In the deck: slide 6 has the ν formula and the loop counts; backup 12 has the derivation, as the mean “excess degree” of a stop reached along a link.</p></div>
    </div>
    <div class="figure" data-step="8"><img src="../../deck/assets/stub_matching.png" style="width:100%"><div class="cap">20,000 stub matchings: self-loops (left) and double links (right) against the Poisson.</div></div>
  </div>
</div>
```

**Emma:** [0] Note seven: more explanation on nu, and the maths behind it.

**George:** [1] Arrive at a stop by following a random link. Nu is the average number of other links that stop has: how many new stops one more step reaches. Here nu is 1.89.

**George:** [2] Step one: a link is more likely to lead to a busy junction than to a quiet stop. The chance of arriving at a stop with k links is k times p k, over the mean degree, where p k is the share of stops with k links.

**George:** [2] Proof. There are two m link ends. The n times p k stops with k links own k times n times p k of them. So a random link end belongs to such a stop with chance k n p k over two m. And two m is n times the mean degree, so that's k p k over the mean degree.

**George:** [3] Step two: the mean degree of the stop you arrive at is the sum of k, times k p k over the mean degree. That's the mean of k squared over the mean of k: 14,312 over 4,948, which is 2.89. That's bigger than the mean degree, 2.52. It's the friendship paradox: your friends have more friends than you do, on average.

**George:** [3] And it can never be smaller. The mean of k squared over the mean of k, minus the mean of k, is the mean of k squared minus the mean of k all squared, over the mean of k. That's the variance of k over the mean of k, which can't be negative. Here it's 0.94 over 2.52: 0.37.

**George:** [4] Step three: one of those links is the one you came in on, so the number of onward links is one less. Nu is the mean of k squared over the mean of k, minus one. Equivalently, the sum of k v times k v minus one, over the sum of k v: 9,364 over 4,948, which is 1.89.

**Emma:** [5] Why does it matter?

**George:** [5] First, nu is the branching factor of a search. Each step outwards multiplies the frontier by about nu. As an estimate, in a random graph with these degrees, about the mean degree times nu to the power d minus one stops are exactly d links away. For d equals 10 that's about 784, and about 1,660 stops, 85% of all of them, are within 10 links. From Victoria Centre W1, the real network reaches only 244 stops within 10 links, and 1,835 within 40. That's geography.

**George:** [5] Second, the giant component. For a random graph with given degrees, a giant connected piece exists when nu is above one, and not when it's below one. That's Molloy and Reed, 1995. Here nu is 1.89.

**George:** [6] Third, nu sets how many self-loops and double links stub matching makes. The expected number of self-loops is the sum over stops of k v choose two, over two m minus one. That's 0.946, about nu over two.

**George:** [6] Proof. In a uniform pairing, a given stub's partner is equally likely to be any of the other two m minus one stubs, by symmetry. So each of the k v choose two pairs of v's own stubs is matched with chance one over two m minus one. Adding up the chances gives the expected count, by linearity of expectation.

**George:** [7] The expected number of double links is the sum over pairs of stops u and v of two times k u choose two, times k v choose two, over two m minus one times two m minus three. That's 0.895, about nu squared over four.

**George:** [7] Proof. A double link between u and v needs two stubs of u, in k u choose two ways, two stubs of v, in k v choose two ways, and one of the two ways to pair the two with the two. Two given pairs are both matched with chance one over two m minus one, times one over two m minus three, because, given the first pair, the other two m minus two stubs are again a uniform pairing. Then use linearity again.

**George:** [7] The approximations: the sum over pairs is about half the square of the sum of k v choose two, and two m minus one times two m minus three is about two m squared. Those give nu over two and nu squared over four.

**George:** [8] Then a cited result. For large n, both counts are Poisson, and independent. That's from van der Hofstad's book, chapter seven. So the chance that a stub matching is simple is about e to the minus nu over two, minus nu squared over four: e to the minus 0.946 minus 0.895, which is 0.159.

**George:** [8] In 20,000 runs there were 0.942 loops and 0.889 double links on average, and 16.1% of runs were simple. The simulated variances, 0.943 and 0.887, are close to the means, as a Poisson count's should be. In the deck, slide six has the nu formula and the loop counts, and backup twelve has the derivation, as the mean excess degree of a stop reached along a link.

## Note 8 · Real against random: paths and triangles
eyebrow: Note 8 · Slide 7

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 8</div>
  <div class="q">“More maths on slide 5, with real examples from the dataset and real-world context” (real against random, now slide 7)</div>
</div>
<div class="swap">
  <div class="cols c40" data-step="1-2">
    <div class="card navy" data-step="1">
      <h3>Short answer</h3>
      <p>Random graphs spread out <b>exponentially</b>; a road network spreads out like a <b>map</b>. So real paths are <b>3.2–4.3 times longer</b>.</p>
      <p style="margin-top:12px">Bus routes loop round at termini and town centres, so there are <b>20–50 times more triangles</b> than chance gives.</p>
    </div>
    <div class="card" data-step="2">
      <h3>Path length, step by step (estimates)</h3>
      <p class="small"><b>1. Random graph.</b> Within $d$ links of a stop there are about $\langle k\rangle^d$ stops. Setting $\langle k\rangle^d=n$:</p>
      <div>$$\ell_{\text{random}}\approx\frac{\ln n}{\ln\langle k\rangle}=\frac{\ln1964}{\ln2.519}\approx8.2\qquad(\text{measured }7.9)$$</div>
      <p class="small"><b>2. Configuration model.</b> About $\langle k\rangle\nu^{\ell-1}$ stops are $\ell$ links away (note 7). Setting that equal to $n$:</p>
      <div>$$\ell\approx\frac{\ln(n/\langle k\rangle)}{\ln\nu}+1\approx11.4\qquad(\text{measured }10.8)$$</div>
      <p class="small"><b>3. A map.</b> Along a road the stops within $d$ links grow like $d$, across a map like $d^2$. So typical distances grow like $\sqrt n\approx44$, not like $\ln n$. The real mean is <b>34.2</b>.</p>
    </div>
  </div>
  <div class="cols c55" data-step="3-3">
    <div class="stack">
      <div class="card" data-step="3">
        <h3>In Nottingham: example journeys</h3>
        <table>
          <tr><th>From</th><th>To</th><th class="num">Stops</th></tr>
          <tr><td>Clifton Library</td><td>Arnold High Street (ASDA)</td><td class="num">35</td></tr>
          <tr><td>Beeston Interchange</td><td>Arnold High Street</td><td class="num">34</td></tr>
          <tr><td>Bulwell Bus Station</td><td>Carlton Square</td><td class="num">42</td></tr>
        </table>
        <p class="small" style="margin-top:8px">The median distance between two stops is 33 stops; the middle 80% of pairs are 14–55 stops apart.</p>
      </div>
      <div class="card" data-step="3">
        <h3>The diameter: 102 stops</h3>
        <p class="small">Loughborough Endowed Schools to Miners Welfare. The longest journey by time is <b>102 minutes (63.7 km)</b>, Loughborough Endowed Schools to Fernwood. Random graphs with the same size or degrees: about <b>19–26</b>.</p>
        <p class="small" style="margin-top:6px">A random network would be like every stop having express links to far-off places. Buses call at every stop along a road.</p>
      </div>
    </div>
    <div class="figure" data-step="3"><img src="../../deck/assets/diameter.png" style="height:600px"><div class="cap">The diameter: 102 stops, Loughborough to Miners Welfare.</div></div>
  </div>
  <div class="cols c50" data-step="4-5">
    <div class="card" data-step="4">
      <h3>Clustering</h3>
      <p class="small">The share of the pairs of a stop's neighbours that are linked themselves (Watts and Strogatz 1998):</p>
      <div class="eq-big">$$C=\frac1n\sum_i\frac{t_i}{\binom{k_i}{2}}$$</div>
      <p class="small">In G(n, p) two neighbours are linked with chance $p=0.0013$, independently of everything else, so a stop's expected clustering is exactly $p$. networkx counts stops with fewer than 2 neighbours as 0, and 28% of a random graph's stops are like that: about $0.72\times0.0013=0.0009$; measured 0.00097.</p>
      <p class="small" style="margin-top:6px"><b>Estimate, with the real degrees:</b> $C\approx\nu^2/(n\langle k\rangle)=0.0007$. Measured: 0.0007 (stub matching), 0.0004 (swaps).</p>
      <p style="margin-top:6px"><b>Nottingham: 0.028, 30 to 80 times more.</b></p>
    </div>
    <div class="card" data-step="5">
      <h3>Expected triangles</h3>
      <p class="small">In G(n, p) each of the $\binom n3$ triples of stops is a triangle with chance $p^3$, so, by linearity of expectation,</p>
      <div class="eq-big">$$\mathbb E[T]=\binom n3p^3=2.7\approx\tfrac16\langle k\rangle^3 .$$</div>
      <p class="small"><b>Estimate, with the real degrees:</b> $\nu^3/6=1.1$.</p>
      <p class="big" style="margin-top:14px">54</p>
      <p><b>triangles in Nottingham.</b></p>
    </div>
  </div>
  <div class="cols c60" data-step="6">
    <div class="card" data-step="6">
      <h3>Where the triangles come from</h3>
      <ul class="small">
        <li><b>A block of four estate stops all joined to each other, giving 4 triangles:</b> Lark Hill Village, Bransdale Road, Clifton Lane The Dip and Clifton Pastures, in Clifton.</li>
        <li><b>A town-centre one-way system:</b> Arnold Front Street, High Street ASDA and Croft Road.</li>
        <li><b>A park and ride turning area:</b> Queens Drive Clifton Bridge North, Queens Drive P+R and B&amp;Q Warehouse.</li>
        <li><b>A market-square loop:</b> Bingham Market Place, Langar Road and the White Lion.</li>
        <li><b>Junctions:</b> Canning Circus (Derby Road and Ilkeston Road) with Cathedral; Forest Road, Huntingdon Street and Forest Recreation Ground.</li>
      </ul>
    </div>
    <div class="card navy" data-step="6">
      <h3>In the deck</h3>
      <p class="small" style="color:#F2EFE8">Slide 7 has the two charts; the formulas for $\ell$ and $C$, with the random-graph values labelled as estimates; the Clifton–Arnold example; and the triangle examples.</p>
      <p class="small" style="color:#C9CED9;margin-top:8px">Random failures moved to “what's next” (backup 16), as you asked.</p>
    </div>
  </div>
</div>
```

**Emma:** [0] Note eight: more maths on real against random, which is now slide seven, with real examples from the dataset and real-world context.

**George:** [1] The short answer has two parts. Random graphs spread out exponentially, while a road network spreads out like a map, so real paths are 3.2 to 4.3 times longer. And bus routes loop round at termini and town centres, so there are 20 to 50 times more triangles than chance gives.

**George:** [2] Path length, step by step. These are estimates. First, a random graph. Within d links of a stop there are about the mean degree to the power d stops. Setting that equal to n gives a typical path of log n over log of the mean degree: log 1,964 over log 2.519, which is about 8.2. The measured value is 7.9.

**George:** [2] Second, the configuration model. About the mean degree times nu to the power l minus one stops are l links away, from note seven. Setting that equal to n gives l of about log of n over the mean degree, over log nu, plus one: about 11.4. The measured value is 10.8.

**George:** [2] Third, a map. Along a road, the number of stops within d links grows like d, and across a map like d squared. So typical distances grow like the square root of n, about 44, not like log n. The real mean is 34.2.

**George:** [3] In Nottingham, some example journeys. Clifton Library to Arnold High Street, by the ASDA, is 35 stops. Beeston Interchange to Arnold High Street is 34, and Bulwell Bus Station to Carlton Square is 42. The median distance between two stops is 33 stops, and the middle 80% of pairs are 14 to 55 stops apart.

**George:** [3] The diameter is 102 stops, from Loughborough Endowed Schools to Miners Welfare. The longest journey by time is 102 minutes, 63.7 kilometres, from Loughborough Endowed Schools to Fernwood. In random graphs with the same size or degrees, the diameter is about 19 to 26. In real-world terms, a random network would be like every stop having express links to far-off places. Buses instead call at every stop along a road.

**George:** [4] Clustering is the share of the pairs of a stop's neighbours that are linked themselves, from Watts and Strogatz, 1998. In G n p two neighbours are linked with chance p, 0.0013, independently of everything else, so a stop's expected clustering is exactly p.

**George:** [4] Networkx counts stops with fewer than two neighbours as nought, and 28% of a random graph's stops are like that. So the average is about 0.72 times 0.0013, which is 0.0009, and the measured value is 0.00097. An estimate with the real degrees is nu squared, over n times the mean degree: 0.0007. Measured, it's 0.0007 with stub matching and 0.0004 with swaps. Nottingham has 0.028: 30 to 80 times more.

**George:** [5] Expected triangles. In G n p each of the n choose three triples of stops is a triangle with chance p cubed. So, by linearity of expectation, the expected number of triangles is n choose three, times p cubed: 2.7, which is about the mean degree cubed over six. An estimate with the real degrees is nu cubed over six: 1.1. Nottingham has 54.

**Emma:** [6] Where do they come from?

**George:** [6] Real examples. A block of four estate stops all joined to each other, giving four triangles: Lark Hill Village, Bransdale Road, Clifton Lane The Dip and Clifton Pastures, in Clifton. A town-centre one-way system: Arnold Front Street, High Street ASDA and Croft Road. A park and ride turning area: Queens Drive Clifton Bridge North, the Queens Drive park and ride, and B&Q Warehouse.

**George:** [6] A market-square loop: Bingham Market Place, Langar Road and the White Lion. And junctions: Canning Circus, where Derby Road meets Ilkeston Road, with Cathedral; and Forest Road, Huntingdon Street and Forest Recreation Ground.

**George:** [6] In the deck, slide seven has the two charts, the formulas for the path length and clustering, with the random-graph values labelled as estimates, the Clifton to Arnold example, and the triangle examples. Random failures moved to what's next, backup sixteen, as you asked.

## Note 9 · Modularity, with real-world context
eyebrow: Note 9 · Slide 8

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 9</div>
  <div class="q">“More maths and real-world comparable context on slide 6” (communities, now slide 8)</div>
</div>
<div class="swap">
  <div class="cols c40" data-step="1-2">
    <div class="figure" data-step="1"><img src="../../deck/assets/louvain_map.png" style="height:640px"><div class="cap">Louvain: 34 communities, Q = 0.92.</div></div>
    <div class="stack">
      <div class="card" data-step="1">
        <h3>Short answer</h3>
        <p>Modularity $Q$ measures how much more a split keeps links inside its groups than chance would. The 34 communities keep <b>95.6%</b> of links inside, where chance gives <b>3.6%</b>. They are recognisable places: Clifton, Bulwell, West Bridgford, Beeston, Arnold, Bingham...</p>
      </div>
      <div class="card" data-step="2">
        <h3>The definition (Newman and Girvan 2004)</h3>
        <div class="eq-big">$$Q=\frac1{2m}\sum_{i,j}\left[A_{ij}-\frac{k_ik_j}{2m}\right]\delta(c_i,c_j)$$</div>
        <ul class="small">
          <li>$A_{ij}$ is 1 if stops $i$ and $j$ are linked.</li>
          <li>$k_ik_j/2m$ is about how many links stub matching would put between them: each of $i$'s $k_i$ stubs meets one of $j$'s $k_j$ stubs with chance about $1/2m$.</li>
          <li>$\delta(c_i,c_j)$ is 1 if they are in the same community.</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="cols c50" data-step="3-4">
    <div class="card" data-step="3">
      <h3>Community by community</h3>
      <p>For a community $c$: $l_c$ = links inside it, $d_c$ = its stops' degrees added up. Inside $c$,</p>
      <div>$$\sum_{i,j\in c}A_{ij}=2l_c\ \ (\text{each inside link counted from both ends}),\qquad \sum_{i,j\in c}k_ik_j=d_c^2 .$$</div>
      <div class="eq-big">$$Q=\sum_c\left[\frac{l_c}{m}-\left(\frac{d_c}{2m}\right)^2\right]$$</div>
      <p class="small">$l_c/m$: the share of links inside $c$. $(d_c/2m)^2$: the chance that both ends of a link land in $c$ if link ends are placed at random.</p>
      <p style="margin-top:6px">Over all 34 communities: $0.956-0.036=0.920$.</p>
    </div>
    <div class="card" data-step="4">
      <h3>A worked community: Clifton</h3>
      <p>99 stops, $l_c=136$ links inside, 9 links leaving. Each inside link gives 2 ends and each leaving link 1, so $d_c=2\times136+9=281$:</p>
      <div class="eq-big">$$Q_{\text{Clifton}}=\frac{136}{2474}-\left(\frac{281}{4948}\right)^2=0.0550-0.0032=0.0517$$</div>
      <p class="small">The city centre: 107 stops, 143 links inside, 18 leaving. Newark on Trent and Balderton: 56 stops, 1 link leaving.</p>
    </div>
  </div>
  <div class="cols c45" data-step="5-6">
    <div class="card" data-step="5">
      <h3>Is 0.92 impressive?</h3>
      <p>Sparse spatial graphs always score high, so compare like with like.</p>
      <ul>
        <li>The best split of a random graph with the same size or degrees reaches only <b>0.72–0.78</b>, so these communities are real.</li>
        <li>With the same 16 parts: Louvain <b>0.90</b>, plain-distance clusters <b>0.86</b>, NCT's colour lines <b>0.77</b>.</li>
      </ul>
    </div>
    <div class="stack">
      <div class="card" data-step="6">
        <h3>Real-world comparison: the colour lines</h3>
        <p class="small">A colour line is a <b>corridor brand</b>: orange (routes 34–36) has stops in 10 communities. A community is an <b>area</b>: Clifton is served by four colour lines (navy at 44 of its stops, grey 17, sea blue 10, green 6), plus 22 stops on uncoloured routes.</p>
        <p class="small" style="margin-top:6px">The communities match how people would name parts of Nottingham; the colours match how NCT sells its routes.</p>
      </div>
      <div class="figure" data-step="6"><img src="../../deck/assets/colour_lines_maps.png" style="width:86%"><div class="cap">NCT's colour lines (left) and the communities (right).</div></div>
    </div>
  </div>
  <div class="cols c50" data-step="7">
    <div class="card" data-step="7">
      <h3>One more piece of maths: the resolution limit</h3>
      <p class="small">Merging communities $c$ and $d$, joined by $e_{cd}$ links, changes $Q$ by</p>
      <div class="eq-big">$$\Delta Q=\frac{e_{cd}}{m}-\frac{d_c\,d_d}{2m^2}.$$</div>
      <p class="small"><b>Proof.</b> The $e_{cd}$ links become inside links: $+e_{cd}/m$. The chance term $(d_c/2m)^2+(d_d/2m)^2$ becomes $((d_c+d_d)/2m)^2$, larger by $2d_cd_d/(2m)^2=d_cd_d/2m^2$.</p>
      <p class="small" style="margin-top:6px">So a merge raises $Q$ exactly when $d_c\,d_d\lt 2m\,e_{cd}$. With one link, $2m\,e_{cd}=4{,}948$: two equal communities, each with $d\lt\sqrt{4948}\approx70$ (about 28 stops), would always be merged, however separate they look. The threshold depends on the size of the whole network: <b>Fortunato and Barthélemy's resolution limit (2007)</b>.</p>
    </div>
    <div class="stack">
      <div class="card" data-step="8">
        <h3>Our smallest community</h3>
        <p class="small">A second, small Arnold community: 18 stops, $d=42$. One link to Arnold ($d=160$), one to Sherwood ($d=203$).</p>
        <ul class="small">
          <li>Merging with Arnold: $42\times160=6{,}720\gt4{,}948$, so $\Delta Q=-0.00015$.</li>
          <li>Merging with Sherwood: $\Delta Q=-0.00029$.</li>
        </ul>
        <p style="margin-top:6px">It survives because its neighbours are big.</p>
      </div>
      <div class="card navy" data-step="8">
        <p class="small" style="color:#F2EFE8">In the deck, slide 8 has the $Q$ formula with each symbol defined, 95.6% against 3.6%, how Louvain works (note 12), the literature strip (note 20) and the chart at 16 parts.</p>
      </div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note nine: more maths and real-world context on the communities, which are now slide eight.

**George:** [1] Modularity, Q, measures how much more a split keeps links inside its groups than chance would. Nottingham's 34 communities keep 95.6% of links inside, where chance gives 3.6%. And they're recognisable places: Clifton, Bulwell, West Bridgford, Beeston, Arnold, Bingham and so on.

**George:** [2] The definition is Newman and Girvan's, from 2004. Q is one over two m, times the sum over all pairs of stops i and j of A i j minus k i k j over two m, times delta of c i and c j. A i j is one if stops i and j are linked. k i k j over two m is about how many links stub matching would put between them, because each of i's k i stubs meets one of j's k j stubs with chance about one over two m. And the delta is one if they're in the same community.

**George:** [3] Now community by community. For a community c, let l c be the number of links inside it, and d c its stops' degrees added up. Inside c, the A i j add up to twice l c, because each inside link is counted from both ends. And the k i k j add up to d c squared. So Q is the sum over communities of l c over m, minus d c over two m, all squared.

**George:** [3] Reading it: l c over m is the share of links inside c. And d c over two m, squared, is the chance that both ends of a link land in c if link ends are placed at random. Over all 34 communities that's 0.956 minus 0.036: 0.920.

**George:** [4] A worked community: Clifton. It has 99 stops, 136 links inside, and 9 links leaving. Each inside link gives two ends and each leaving link one, so d c is two times 136, plus 9: 281. So Q for Clifton is 136 over 2,474, minus 281 over 4,948 squared: 0.0550 minus 0.0032, which is 0.0517. For comparison, the city centre has 107 stops, 143 links inside and 18 leaving. Newark on Trent and Balderton has 56 stops and just one link leaving.

**Emma:** [5] Is 0.92 impressive?

**George:** [5] Sparse spatial graphs always score high, so you compare like with like. The best split of a random graph with the same size or degrees reaches only 0.72 to 0.78, so these communities are real. And with the same 16 parts, Louvain gets 0.90, plain-distance clusters 0.86, and NCT's colour lines 0.77.

**George:** [6] The real-world comparison is the colour lines. A colour line is a corridor brand: for example, orange, routes 34 to 36, has stops in 10 communities. A community is an area: Clifton is served by four colour lines, navy at 44 of its stops, grey at 17, sea blue at 10 and green at 6, plus 22 stops on uncoloured routes. The communities match how people would name parts of Nottingham, while the colours match how NCT sells its routes.

**George:** [7] One more piece of maths, beyond the course: the resolution limit. Merging two communities c and d, joined by e c d links, changes Q by e c d over m, minus d c times d d, over two m squared.

**George:** [7] Proof. The e c d links between them become inside links, adding e c d over m. And the chance term, d c over two m squared plus d d over two m squared, becomes d c plus d d, over two m, squared. That's larger by two d c d d over two m squared, which is d c d d over two m squared. So a merge raises Q exactly when d c times d d is less than two m times e c d.

**George:** [7] With one link between them, two m times e c d is 4,948. So two equal communities, each with a total degree below the square root of 4,948, about 70, which is about 28 stops, would always be merged, however separate they look. The threshold depends on the size m of the whole network. That's Fortunato and Barthélemy's resolution limit, from 2007.

**George:** [8] Our smallest community is a second, small Arnold community: 18 stops, with d equal to 42. It has one link to Arnold, which has d equal to 160, and one to Sherwood, with d equal to 203. Merging with Arnold: 42 times 160 is 6,720, which is more than 4,948, so Q would change by minus 0.00015. Merging with Sherwood would change it by minus 0.00029. It survives because its neighbours are big.

**George:** [8] In the deck, slide eight has the Q formula with each symbol defined, 95.6% against 3.6%, how Louvain works, the literature strip, and the chart at 16 parts.

## Note 10 · NMI and the Rand index, labelled as next
eyebrow: Note 10 · Slide 9 and backup 15

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 10</div>
  <div class="q">“Label NMI and Rand index as what's happening next”</div>
</div>
<div class="cols c50">
  <div class="stack">
    <div class="card navy" data-step="1">
      <h3>Done</h3>
      <p>Slide 9's next list has “Comparing splits: how far two splits agree: NMI and the adjusted Rand index”. Backup 15 is labelled <b>WHAT'S NEXT · COMPARING SPLITS</b>.</p>
    </div>
    <div class="card" data-step="2">
      <h3>NMI: normalised mutual information</h3>
      <p class="small">If I know a stop's community, how much do I learn about its colour line?</p>
      <div>$$\mathrm{NMI}(X,Y)=\frac{2\,I(X;Y)}{H(X)+H(Y)}$$</div>
      <div>$$H(X)=-\sum_x p_x\log p_x,\qquad I(X;Y)=\sum_{x,y}p_{xy}\log\frac{p_{xy}}{p_x\,p_y}$$</div>
      <p class="small">1 for identical splits, 0 for unrelated ones (Danon et al. 2005).</p>
    </div>
  </div>
  <div class="stack">
    <div class="card" data-step="3">
      <h3>The adjusted Rand index (ARI)</h3>
      <p class="small">Look at every <b>pair</b> of stops: two splits agree on a pair if both put it together or both put it apart. The Rand index is the share of pairs they agree on; “adjusted” subtracts the agreement expected by chance (Hubert and Arabie 1985). With $n_{xy}$ stops in group $x$ of one split and $y$ of the other, and group sizes $a_x$, $b_y$:</p>
      <div>$$\mathrm{ARI}=\frac{\sum_{x,y}\binom{n_{xy}}2-E}{\tfrac12\big[\sum_x\binom{a_x}2+\sum_y\binom{b_y}2\big]-E}$$</div>
      <div>$$E=\frac{\sum_x\binom{a_x}2\sum_y\binom{b_y}2}{\binom n2}$$</div>
      <p class="small">0 means “no better than chance”; 1 means identical.</p>
    </div>
    <div class="card" data-step="4">
      <h3>First values</h3>
      <p>NCT's colour lines against the communities: <b>NMI 0.57, ARI 0.19</b>. Some agreement, but clearly different splits.</p>
    </div>
  </div>
</div>
```

**Emma:** [0] Note ten: label NMI and the Rand index as what's happening next.

**George:** [1] Done. Slide nine's next list has "Comparing splits: how far two splits agree", with NMI and the adjusted Rand index. And backup fifteen is labelled what's next, comparing splits.

**George:** [2] In case you're asked what they are: both measure how far two splits of the same stops agree. NMI, normalised mutual information, asks: if I know a stop's community, how much do I learn about its colour line? It's two times the mutual information of the two splits, over the sum of their entropies. The entropy H of X is minus the sum of p x log p x, and the mutual information is the sum over pairs of groups of p x y, times log of p x y over p x times p y. NMI is one for identical splits and nought for unrelated ones. That's from Danon and colleagues, 2005.

**George:** [3] The adjusted Rand index looks at every pair of stops. Two splits agree on a pair if both put it together, or both put it apart. The Rand index is the share of pairs they agree on. Adjusted means it subtracts the agreement expected by chance, from a 1985 paper on comparing partitions. The formula is on the screen: the pairs together in both splits, minus their expected number, scaled so that nought means no better than chance and one means identical.

**George:** [4] The first values: NCT's colour lines against the communities give an NMI of 0.57 and an adjusted Rand index of 0.19. There's some agreement, but they're clearly different splits.

## Note 11 · Formulas in LaTeX
eyebrow: Note 11 · Every slide

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 11</div>
  <div class="q">“Formulas need to be in LaTeX”</div>
</div>
<div class="cols c50">
  <div class="card navy" data-step="1">
    <h3>Done</h3>
    <p>Every formula in the deck is typeset with <b>KaTeX</b>, which uses the same fonts and layout as LaTeX: <b>22 formulas</b> across the talk and the backups.</p>
    <ul style="margin-top:10px">
      <li>The LaTeX source of each is in <code>deck/equations.js</code>.</li>
      <li>It pastes straight into the report inside <code>\[ ... \]</code>.</li>
      <li>In PowerPoint, paste it via Insert › Equation › LaTeX if you want an editable copy.</li>
    </ul>
  </div>
  <div class="card" data-step="2">
    <h3>For example: the modularity on slide 8</h3>
    <p class="small">The source:</p>
    <pre style="font-size:21px;background:#F2EFE8;border-radius:10px;padding:12px;white-space:pre-wrap">Q=\sum_c\left[\frac{l_c}{m}-\left(\frac{d_c}{2m}\right)^2\right]</pre>
    <p class="small" style="margin-top:12px">Typeset:</p>
    <div class="eq-big">$$Q=\sum_c\left[\frac{l_c}{m}-\left(\frac{d_c}{2m}\right)^2\right]$$</div>
  </div>
</div>
```

**Emma:** [0] Note eleven: formulas need to be in LaTeX.

**George:** [1] Done. Every formula in the deck is typeset with KaTeX, which uses the same fonts and layout as LaTeX. There are 22 formulas across the talk and the backups. The LaTeX source of each one is in the deck's equations file, and it pastes straight into the report inside display-maths brackets. In PowerPoint you can paste it through Insert, Equation, LaTeX, if you want an editable copy.

**George:** [2] For example, here's the modularity formula from slide eight: first the LaTeX source, and below it the same formula typeset.

## Note 12 · How Louvain works, with real examples
eyebrow: Note 12 · Slide 8

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 12</div>
  <div class="q">“Explain how Louvain works in real world examples”</div>
</div>
<div class="swap">
  <div class="cols c40" data-step="1-2">
    <div class="card navy" data-step="1">
      <h3>Short answer</h3>
      <p>Louvain (Blondel et al. 2008) is a greedy “join the neighbours if it helps” method, repeated at bigger and bigger scales.</p>
      <p style="margin-top:12px">Like sorting streets into delivery rounds, then rounds into depots.</p>
    </div>
    <div class="card" data-step="2">
      <h3>Phase 1: local moves, step by step</h3>
      <ol class="small">
        <li>Every stop starts in its own community.</li>
        <li>Take a stop $i$ and try moving it into each neighbour's community $C$. If $i$ has $k_i$ links, $k_{i,C}$ of them into $C$, the move changes $Q$ by
          <div class="eq-big">$$\Delta Q=\frac{k_{i,C}}{m}-\frac{k_i\,d_C}{2m^2}.$$</div>
          <b>Proof:</b> the merge formula of note 9, with $i$ alone as one community ($d=k_i$) and $e=k_{i,C}$ links to $C$. The first term is the reward (links that become inside links); the second is the cost (how many you'd expect anyway: big communities attract links by chance).</li>
        <li>Make the move with the biggest positive $\Delta Q$; if none is positive, stay.</li>
        <li>Sweep through all the stops again and again until no move helps.</li>
      </ol>
    </div>
  </div>
  <div class="cols c50" data-step="3-3">
    <div class="card" data-step="3">
      <h3>A Nottingham example ($m=2{,}474$)</h3>
      <p class="small">A stop in the middle of the Clifton estate has 2 links, both into a growing Clifton group with, say, $d_C=50$:</p>
      <div>$$\Delta Q=\frac{2}{2474}-\frac{2\times50}{2\times2474^2}=0.000808-0.000008=0.000800\gt0,$$</div>
      <p class="small">so it joins. Stop by stop, a whole road joins up.</p>
    </div>
    <div class="card" data-step="3">
      <h3>Small group or big group?</h3>
      <p class="small">A stop with one link to a small group ($d=50$) and one to a big group ($d=200$):</p>
      <ul class="small"><li>joining the small one gives $0.000396$;</li><li>joining the big one gives $0.000372$.</li></ul>
      <p style="margin-top:8px">So it joins the small one: joining a big group is “less surprising”, so it is worth less.</p>
    </div>
  </div>
  <div class="cols c50" data-step="4">
    <div class="card" data-step="4">
      <h3>Phase 2: zoom out</h3>
      <ul class="small">
        <li>Squash each community into one vertex. Links inside become a self-loop; links between communities become weighted links.</li>
        <li>The squashed graph has exactly the same $Q$ (proved in note 19), so phase 1 on it keeps raising the same $Q$.</li>
        <li>Repeat phase 1 on this smaller graph: whole estates now join neighbouring estates if that raises $Q$.</li>
      </ul>
      <p style="margin-top:12px"><b>The real-world analogy.</b> A parcel firm assigns each street to the round it shares most roads with, but avoids overloading big rounds. Then it groups rounds into depots the same way.</p>
    </div>
    <div class="stack">
      <div class="card" data-step="5">
        <h3>In Nottingham</h3>
        <p class="big" style="font-size:44px">1,964 → 775 → 291 → 86 → 36 → 34</p>
        <p class="small" style="margin-top:8px">One run's levels. The best of 20 runs ends at 34 communities, $Q=0.92$. The order of the sweep is random, so runs can differ slightly: that is why I take the best of 20.</p>
        <p class="small" style="margin-top:6px">Leiden (Traag et al. 2019) finds 35 communities, also $Q=0.92$, agreeing with Louvain at NMI 0.91.</p>
      </div>
      <div class="card navy" data-step="5"><p class="small" style="color:#F2EFE8">In the deck: slide 8 has a “How Louvain works” box with the 1,964 → 775 → 291 → 86 → 36 → 34 levels.</p></div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note twelve: explain how Louvain works, with real-world examples.

**George:** [1] Louvain, from Blondel and colleagues in 2008, is a greedy "join the neighbours if it helps" method, repeated at bigger and bigger scales. It's like sorting streets into delivery rounds, then rounds into depots.

**George:** [2] Phase one: local moves. Every stop starts in its own community. Take a stop i, and try moving it into each neighbour's community, C. Say i has k i links, k i C of them into C. Then the move changes Q by k i C over m, minus k i times d C, over two m squared.

**George:** [2] Proof: this is the merge formula from note nine, with i on its own as one community, so its d is k i, and e is k i C links to C. The first term is the reward: links that become inside links. The second is the cost: how many such links you'd expect anyway, since big communities attract links by chance. Make the move with the biggest positive change; if none is positive, stay. Then sweep through all the stops again and again, until no move helps.

**George:** [3] A Nottingham example, with m equal to 2,474. A stop in the middle of the Clifton estate has two links, both to stops in a growing Clifton group with, say, d C equal to 50. The change is two over 2,474, minus two times 50, over two times 2,474 squared: 0.000808 minus 0.000008, which is 0.000800. That's positive, so it joins. Stop by stop, a whole road joins up.

**George:** [3] Now take a stop with one link to a small group, with d equal to 50, and one link to a big group, with d equal to 200. Joining the small one gives 0.000396, and joining the big one gives 0.000372. So it joins the small one: joining a big group is less surprising, so it's worth less.

**George:** [4] Phase two: zoom out. Squash each community into one vertex. Links inside become a self-loop, and links between communities become weighted links. The squashed graph has exactly the same Q, which is proved in note nineteen, so phase one on it keeps raising the same Q. Repeat phase one on this smaller graph: whole estates now join neighbouring estates if that raises Q.

**George:** [4] The real-world analogy: a parcel firm assigns each street to the round it shares most roads with, but avoids overloading big rounds. Then it groups rounds into depots the same way.

**George:** [5] In Nottingham, in one run: 1,964 stops, then 775 groups, then 291, 86, 36 and 34. The best of 20 runs ends at 34 communities, with Q equal to 0.92. The order of the sweep is random, so different runs can differ slightly. That's why I take the best of 20. Leiden, from Traag and colleagues in 2019, finds 35 communities, also with Q equal to 0.92, agreeing with Louvain at an NMI of 0.91. In the deck, slide eight has a "How Louvain works" box with those levels.

## Note 13 · Walking between stops
eyebrow: Note 13 · Slides 2 and 9, backup 13

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 13</div>
  <div class="q">“Have we included walking distance and times between stops? If not we should, and label it as coming next rather than tram”</div>
</div>
<div class="swap">
  <div class="cols c40" data-step="1-2">
    <div class="stack">
      <div class="card navy" data-step="1">
        <h3>Short answer</h3>
        <p>Yes: it is <b>built</b>, and partly used. It is the <b>first “next” item</b>, and the tram has been dropped from the plan.</p>
      </div>
      <div class="card" data-step="2">
        <h3>What exists</h3>
        <ul>
          <li><b>16,334 walking links</b> between stops up to 10 minutes apart on foot.</li>
          <li>Measured along OpenStreetMap paths, not straight lines, at 4.8 km/h: 80 m a minute, so 10 minutes = 800 m.</li>
          <li><b>14,020</b> of them join stops that no bus link joins.</li>
        </ul>
      </div>
    </div>
    <div class="figure" data-step="2"><img src="../../deck/assets/weighted_graph.png" style="width:100%"><div class="cap">The city centre: bus links coloured by route, walking links in grey. Walking paths © OpenStreetMap contributors (ODbL).</div></div>
  </div>
  <div class="cols c50" data-step="3">
    <div class="card" data-step="3">
      <h3>First results</h3>
      <table style="font-size:23px">
        <tr><th>Check</th><th>Bus only</th><th>With walking</th></tr>
        <tr><td>Mean journey respecting direction (no waiting)</td><td>44.1 min</td><td>34.9 min</td></tr>
        <tr><td>Betweenness ranking</td><td>—</td><td>Spearman 0.81 with bus only; walking carries 6.1% of the shortest-path load</td></tr>
        <tr><td>Communities, walks up to 10 min</td><td style="white-space:nowrap">34, $Q=0.92$</td><td>25, $Q=0.87$, NMI 0.79</td></tr>
        <tr><td>Communities, walks up to 5 min</td><td>34</td><td>34, NMI 0.80</td></tr>
      </table>
    </div>
    <div class="swap">
      <div class="figure" data-step="3-3"><img src="../../deck/assets/walking_communities.png" style="width:100%"><div class="cap">Bus links only: 34 communities (left). Plus walks up to 10 minutes: 25 (right).</div></div>
      <div class="stack" data-step="4">
        <div class="card" data-step="4">
          <h3>Coverage</h3>
          <p class="small">81% of people live within 400 m of a stop, and 98.9% within 800 m. The median walk to a stop is 249 m.</p>
        </div>
        <div class="card" data-step="4">
          <h3>Why it comes first</h3>
          <p class="small">It fixes the city-centre problem: routes end at different central stops, not joined in the bus-only graph (note 3). And it touches every part of the network, whereas the tram would add one corridor.</p>
        </div>
        <div class="card navy" data-step="4">
          <p class="small" style="color:#F2EFE8">In the deck: slide 2 lists the walking links as “built, and the next layer to add”; slide 9's first next step is the walking layer; backup 13 shows the first community results.</p>
        </div>
      </div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note thirteen. Have we included walking distances and times between stops? If not we should, and label it as coming next rather than the tram.

**George:** [1] Yes: it's built, and partly used. It's the first next item, and the tram has been dropped from the plan.

**George:** [2] What exists: 16,334 walking links, between stops up to 10 minutes apart on foot. They're measured along OpenStreetMap paths, not straight lines, at 4.8 kilometres an hour. That's 80 metres a minute, so 10 minutes is 800 metres. And 14,020 of them join stops that no bus link joins.

**George:** [3] The first results. Respecting direction and with no waiting, the mean journey falls from 44.1 minutes, bus only, to 34.9 with walking. The betweenness ranking with walking has a Spearman correlation of 0.81 with the bus-only one, and walking carries 6.1% of the shortest-path load. With walks of up to 10 minutes there are 25 communities instead of 34, with Q equal to 0.87, and an NMI of 0.79 with the bus-only split. With walks of up to 5 minutes there are still 34, at an NMI of 0.80.

**George:** [4] Coverage: 81% of people live within 400 metres of a stop, and 98.9% within 800 metres. The median walk to a stop is 249 metres.

**George:** [4] Why does it come first? It fixes the city-centre problem from note three: routes end at different central stops, which aren't joined in the bus-only graph. And it touches every part of the network, whereas the tram would add one corridor. In the deck, slide two lists the walking links as built, and the next layer to add. Slide nine's first next step is the walking layer, and backup thirteen shows the first community results.

## Note 14 · Does Louvain depend on direction?
eyebrow: Note 14 · Slide 8 and backup 10

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 14</div>
  <div class="q">“Does Louvain and most of slide 6 depend on the graph being directional vs undirectional?”</div>
</div>
<div class="cols c50">
  <div class="stack">
    <div class="card navy" data-step="1">
      <h3>Short answer</h3>
      <p>The talk's maths doesn't use direction at all. Every formula on slide 8 ($Q$, $\Delta Q$, Louvain) is about the <b>undirected</b> graph. Direction would be a different model, so I ran it as a check: the communities hardly change.</p>
    </div>
    <div class="card" data-step="2">
      <h3>Why so little changes</h3>
      <ul class="small">
        <li>Directed modularity (Leicht and Newman 2008) changes only the “expected by chance” part: it uses each stop's links out at one end and links in at the other, instead of its total links.</li>
        <li>If every link ran both ways, the two versions would agree exactly.</li>
        <li>Here <b>1,690 of the 1,964 stops (86%)</b> have as many links in as out.</li>
        <li>A one-way link nearly always joins two stops of the same area, so it counts as “inside” either way.</li>
      </ul>
    </div>
  </div>
  <div class="stack">
    <div class="card" data-step="3">
      <h3>The check</h3>
      <p>Directed Louvain finds <b>31 communities</b>. They agree with the undirected 34 at <b>NMI 0.84</b>:</p>
      <ul>
        <li><b>19 of the 34</b> communities come out at least 90% the same;</li>
        <li><b>78%</b> of stops sit in the directed community that best matches their undirected one.</li>
      </ul>
    </div>
    <div class="card" data-step="3"><p class="small">In the deck: backup 10, and the “if asked” line in slide 8's notes.</p></div>
  </div>
</div>
```

**Emma:** [0] Note fourteen. Does Louvain, and most of the communities slide, depend on the graph being directed or undirected?

**George:** [1] The talk's maths doesn't use direction at all. Every formula on slide eight, Q, the change in Q, and Louvain, is about the undirected graph. Taking direction into account would be a different model, so I ran it as a check, and the communities hardly change.

**George:** [2] Why so little changes: directed modularity changes only the "expected by chance" part. It uses each stop's links out at one end and links in at the other, instead of its total links. If every link ran both ways, the two versions would agree exactly. Here 1,690 of the 1,964 stops, 86%, have as many links in as out. And a one-way link nearly always joins two stops of the same area, so it counts as inside either way.

**George:** [3] The check: directed Louvain finds 31 communities. They agree with the undirected 34 at an NMI of 0.84. 19 of the 34 communities come out at least 90% the same, and 78% of stops sit in the directed community that best matches their undirected one. In the deck, that's backup ten, and the "if asked" line in slide eight's notes.

## Note 15 · Commuting and walking, labelled as next
eyebrow: Note 15 · Slide 9, backups 13 and 15

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 15</div>
  <div class="q">“Label commuting and the walking layer in communities (episode 5 content) and slide 10 as what's next”</div>
</div>
<div class="cols c45">
  <div class="card navy" data-step="1">
    <h3>Done</h3>
    <ul>
      <li>Commuting and walking moved off the talk's community slide.</li>
      <li>Backup 13 is now <b>WHAT'S NEXT · COMMUNITIES WITH WALKING AND COMMUTING</b>.</li>
      <li>Old backup 10 (every split scored on one graph) is now backup 15, <b>WHAT'S NEXT · COMPARING SPLITS</b>.</li>
      <li>Slide 9 lists both, under “Communities, further” and “Comparing splits”.</li>
      <li>Podcast episode 5 presents them as next steps too.</li>
    </ul>
  </div>
  <div class="figure" data-step="2"><img src="../../deck/assets/commuting_communities.png" style="width:100%"><div class="cap">On backup 13: the bus network split into 5 communities (left) and the 2011 bus-commuting zones (right). Census: ONS, OGL v3.0.</div></div>
</div>
```

**Emma:** [0] Note fifteen: label commuting, and the walking layer, in communities, and the old slide ten, as what's next.

**George:** [1] Done. Commuting and walking moved off the talk's community slide. Backup thirteen is now labelled what's next: communities with walking and commuting. The old backup ten, which scored every split on one graph, is now backup fifteen, what's next: comparing splits. Slide nine lists both, under "Communities, further" and "Comparing splits". And podcast episode five presents them as next steps too.

**George:** [2] This is what backup thirteen shows for commuting: the five zones that bus commuters form in the 2011 census, next to the bus network split into five communities.

## Note 16 · What do the communities actually show?
eyebrow: Note 16 · Slides 8 and 9

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 16</div>
  <div class="q">“What do these communities actually show? Could we make the buses more efficient by routing within communities? Efficiency of routes, grouping of buses? Slide 12 should be a main slide...”</div>
</div>
<div class="swap">
  <div class="cols c50" data-step="1-2">
    <div class="card navy" data-step="1">
      <h3>Short answer</h3>
      <p>The communities show the network's <b>natural service areas</b>, and the <b>few links that tie them together</b>.</p>
      <p style="margin-top:10px">They don't measure efficiency on their own: that needs passenger demand and costs, which the timetable doesn't have. They do point to where to look.</p>
    </div>
    <div class="card" data-step="2">
      <h3>1. Areas, not lines</h3>
      <p>Each community is a part of Nottingham whose stops are linked mostly to each other: Clifton, Bulwell, West Bridgford...</p>
      <p style="margin-top:8px">NCT's colour lines are <b>corridors</b> that cross several areas: orange (routes 34–36) touches 10 communities.</p>
      <p style="margin-top:8px">Both are sensible: radial lines get people into town, while communities describe local movement.</p>
    </div>
  </div>
  <div class="cols c50" data-step="3-3">
    <div class="stack">
      <div class="card" data-step="3">
        <h3>2. The links between areas: 108 of 2,474 (4.4%)</h3>
        <p class="small">Every journey between two areas must use one of these. Some areas hang on a <b>single</b> link in this timetable: <b>Newark on Trent and Balderton, East Leake and Stanford on Soar, Calverton, and Southwell</b>. A roadworks closure there cuts the area off from the rest of the bus network.</p>
        <p class="small" style="margin-top:6px">Caveat: the feed holds NCT plus some county and Centrebus routes; trentbarton (for example to Stapleford) is not in it.</p>
      </div>
      <div class="card" data-step="3">
        <h3>3. Where an interchange could go</h3>
        <p class="small">The stops at the ends of between-community links are natural transfer points between local and cross-town services.</p>
      </div>
    </div>
    <div class="figure" data-step="3"><img src="../../deck/assets/quotient_bus.png" style="height:600px"><div class="cap">The communities as vertices: Southwell, Calverton, Newark and East Leake each hang on one link.</div></div>
  </div>
  <div class="cols c50" data-step="4-5">
    <div class="card" data-step="4">
      <h3>Could routing within communities be more efficient?</h3>
      <p class="small">A real design idea in transport planning: <b>trunk routes between areas, with local feeder loops inside each area</b>. Our communities could define the areas. But to say it would be <i>more efficient</i>, you need:</p>
      <ul class="small"><li><b>demand:</b> where people actually travel;</li><li><b>cost:</b> buses and drivers needed.</li></ul>
      <p class="small" style="margin-top:6px">The census commuting flows are a start. A measurable next step: the share of bus commuters' journeys that stay inside one community, against those that cross a boundary, and how many changes those need.</p>
    </div>
    <div class="card" data-step="5">
      <h3>The analytics angle</h3>
      <ul class="small">
        <li>Communities are like <b>customer segments</b> found from behaviour rather than from the brand's own categories.</li>
        <li>High-betweenness, low-service stops are like <b>single points of failure</b> in a system architecture.</li>
      </ul>
      <p class="small" style="margin-top:8px">The talk's operator line: “stops with high betweenness but few buses, and the 108 links between communities, are where a closure hurts most and where interchanges could go.”</p>
    </div>
  </div>
  <div class="card" data-step="6" style="align-self:start">
    <h3>On the restructure you asked for</h3>
    <ul>
      <li>Old backup 12 (the weighted close-up) is now part of slide 2.</li>
      <li>The old slides 2 and 3 became four high-level first-look slides: <b>2</b> from timetable to weighted graph; <b>3</b> long chains along roads, with the diameter; <b>4</b> two corridors (betweenness); <b>5</b> the central stops are not the busy stops.</li>
      <li>Rank correlation has its own slide (5), as you chose, so it isn't squeezed in.</li>
      <li>The talk is <b>9 slides</b>, with timings adding up to <b>9:30</b>.</li>
    </ul>
  </div>
</div>
```

**Emma:** [0] Note sixteen. What do these communities actually show? Could we make the buses more efficient by routing within communities? And you wanted the old slide twelve as a main slide.

**George:** [1] The communities show the network's natural service areas, and the few links that tie them together. They don't measure efficiency on their own: that needs passenger demand and costs, which the timetable doesn't have. But they do point to where to look.

**George:** [2] First, areas, not lines. Each community is a part of Nottingham whose stops are linked mostly to each other: Clifton, Bulwell, West Bridgford, and so on. NCT's colour lines are corridors that cross several areas: orange, routes 34 to 36, touches 10 communities. Both are sensible. Radial lines get people into town, while communities describe local movement.

**George:** [3] Second, the links between areas: 108 of the 2,474, which is 4.4%. Every journey between two areas must use one of these. Some areas hang on a single link in this timetable: Newark on Trent and Balderton, East Leake and Stanford on Soar, Calverton, and Southwell. A roadworks closure there cuts the area off from the rest of the bus network. One caveat: the feed holds NCT plus some county and Centrebus routes, and trentbarton, for example to Stapleford, isn't in it.

**George:** [3] Third, where an interchange could go. The stops at the ends of the between-community links are natural transfer points between local and cross-town services.

**Emma:** [4] So could routing within communities be more efficient?

**George:** [4] That's a real design idea in transport planning: trunk routes between areas, with local feeder loops inside each area. Our communities could define the areas. But to say it would be more efficient, you need demand, where people actually travel, and cost, the buses and drivers needed. The census commuting flows are a start. A measurable next step is the share of bus commuters' journeys that stay inside one community, against those that cross a boundary, and how many changes those need.

**George:** [5] There's an analytics angle too. Communities are like customer segments found from behaviour, rather than from the brand's own categories. High-betweenness, low-service stops are like single points of failure in a system architecture. The talk's operator line puts it as: stops with high betweenness but few buses, and the 108 links between communities, are where a closure hurts most and where interchanges could go.

**George:** [6] On the restructure you asked for. The old backup twelve, the weighted close-up, is now part of slide two. The old slides two and three became four high-level first-look slides: two, from timetable to weighted graph; three, long chains along roads, with the diameter; four, two corridors, which is betweenness; and five, the central stops are not the busy stops. Rank correlation has its own slide, five, as you chose, so it isn't squeezed in. The talk is nine slides, with timings adding up to nine and a half minutes.

## Note 17 · Random failures, as a next step
eyebrow: Note 17 · Slide 9 and backup 16

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 17</div>
  <div class="q">“Add random failures to what's next”</div>
</div>
<div class="swap">
  <div class="cols c45" data-step="1-2">
    <div class="stack">
      <div class="card navy" data-step="1">
        <h3>Done, fully moved</h3>
        <p>Slide 9 lists “Random failures and closures: how fast the network falls apart, against theory”. Backup 16 is <b>WHAT'S NEXT · RANDOM FAILURES</b>.</p>
      </div>
      <div class="card" data-step="2">
        <h3>What backup 16 shows</h3>
        <ul>
          <li>The real network <b>halves after 14%</b> of stops fail at random (the average of 30 runs): the largest connected piece falls to half the stops.</li>
          <li>Random graphs with the same degrees halve at <b>28%</b>: the swap samples, and the theory (Callaway et al. 2000).</li>
          <li>G(n, m) halves at <b>30%</b>.</li>
        </ul>
      </div>
    </div>
    <div class="figure" data-step="1"><img src="../../deck/assets/robustness.png" style="width:100%"><div class="cap">The largest connected piece as stops are removed at random.</div></div>
  </div>
  <div class="cols c50" data-step="3-4">
    <div class="card" data-step="3">
      <h3>The theory (cited: Callaway et al. 2000)</h3>
      <p class="small">Remove each stop with chance $f$, keeping it with chance $q=1-f$. Write</p>
      <div>$$G_0(x)=\sum_k p_kx^k,\qquad G_1(x)=\frac{G_0'(x)}{G_0'(1)} .$$</div>
      <p class="small">The share of all stops in the largest piece is then</p>
      <div class="eq-big">$$S=q\,\bigl[1-G_0(u)\bigr],\qquad u=1-q+q\,G_1(u),$$</div>
      <p class="small">where $u$ is the smallest solution in $[0,1]$: the chance that a random link does not lead to the giant piece. With Nottingham's degrees, $S=\tfrac12$ at $f=28.2\%$.</p>
    </div>
    <div class="card" data-step="4">
      <h3>The collapse point</h3>
      <p class="small">A stop reached along a link has on average $\nu$ onward links (note 7); after random removal $q\nu$ of them survive. So the search keeps growing while $q\nu\gt1$ (Molloy and Reed's criterion on the thinned graph):</p>
      <div class="eq-big">$$f_c=1-\frac1\nu=1-\frac1{\kappa-1},\qquad\kappa=\frac{\langle k^2\rangle}{\langle k\rangle}=2.89,$$</div>
      <p class="big" style="margin-top:6px">$f_c=0.47$</p>
      <p class="small">Cohen et al. (2000).</p>
    </div>
  </div>
  <div class="cols c50" data-step="5">
    <div class="card" data-step="5">
      <h3>Why the real network is weaker</h3>
      <p>The degrees are the same, so the cause is the <b>wiring</b>. Real links follow roads, in corridors joined at a few points, so there are few ways round a failure.</p>
      <p style="margin-top:8px">It is not the chains of two-neighbour stops: they are no longer than in the rewired copies (<b>2.01 against 2.16</b> stops on average).</p>
    </div>
    <div class="card" data-step="5">
      <h3>What's next there</h3>
      <ul>
        <li>Targeted closures: removing <b>2%</b> of stops by degree, or <b>9%</b> by betweenness, halves the network.</li>
        <li>Real corridor closures, such as Trent Bridge or the ring road.</li>
        <li>Whether walking links make it more robust.</li>
      </ul>
    </div>
  </div>
</div>
```

**Emma:** [0] Note seventeen: add random failures to what's next.

**George:** [1] Done, and fully moved. Slide nine lists "Random failures and closures: how fast the network falls apart, against theory", and backup sixteen is labelled what's next: random failures.

**George:** [2] What backup sixteen shows: the real network halves after 14% of stops fail at random. That's the average of 30 runs, and halving means the largest connected piece falls to half the stops. Random graphs with the same degrees halve at 28%: that's the swap samples, and also the theory. And G n m halves at 30%.

**George:** [3] The theory is cited, from Callaway and colleagues, 2000. Remove each stop with chance f, keeping it with chance q, one minus f. Write G nought of x for the sum of p k times x to the k, and G one of x for G nought dash of x, over G nought dash of one. Then the share of all stops in the largest piece is S equals q, times one minus G nought of u, where u equals one minus q, plus q times G one of u, and u is the smallest solution between nought and one.

**George:** [3] The idea behind it: u is the chance that following a random link does not lead to the giant piece. Either the stop at the end has failed, with chance one minus q, or it survived but none of its other links lead there, which is q times G one of u. And a stop is in the giant piece if it survives, and not all of its links fail to lead there. With Nottingham's degrees, S is a half at f equals 28.2%.

**George:** [4] The collapse point. A stop reached along a link has on average nu onward links, from note seven, and after random removal q times nu of them survive. So the search keeps growing while q times nu is more than one: that's Molloy and Reed's criterion on the thinned graph. That gives the critical fraction f c equals one minus one over nu, which is one minus one over kappa minus one, where kappa is the mean of k squared over the mean of k: 2.89. So f c is 0.47. That's Cohen and colleagues, also 2000.

**George:** [5] Why is the real network weaker? The degrees are the same, so the cause is the wiring. Real links follow roads, in corridors joined at a few points, so there are few ways round a failure. And it's not the chains of two-neighbour stops: they're no longer than in the rewired copies, 2.01 against 2.16 stops on average.

**George:** [5] What's next there: targeted closures, where removing 2% of stops by degree, or 9% by betweenness, already halves the network; real corridor closures, such as Trent Bridge or the ring road; and whether walking links make it more robust.

## Note 18 · The configuration model: direction and self-loops
eyebrow: Note 18 · Slide 6 and backup 12

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 18</div>
  <div class="q">“Configuration model: does this assume undirected? If directed, how does it change? If undirected, won't self-loops technically change the degree?”</div>
</div>
<div class="swap">
  <div class="cols c45" data-step="1-2">
    <div class="card navy" data-step="1">
      <h3>Short answer</h3>
      <ul>
        <li>Yes, the version in the talk is <b>undirected</b>, like all the talk's maths.</li>
        <li>A directed version exists, and is a <b>next step</b>.</li>
        <li>Self-loops: no, a self-loop doesn't change the degree, <i>if</i> degree counts link ends. But it does reduce the number of distinct neighbours, which is why I only keep simple graphs.</li>
      </ul>
    </div>
    <div class="card" data-step="2">
      <h3>Self-loops and degree</h3>
      <p>In the configuration model a stop's degree is its number of <b>stubs</b> (link ends). A self-loop uses <b>two</b> of the same stop's stubs, so it adds 2 to that stop's degree.</p>
      <p style="margin-top:8px">That is why the adjacency matrix has $A_{vv}=2$: then $\sum_jA_{vj}=k_v$ still holds. So stub matching keeps every degree exactly (note 5).</p>
      <img src="../../deck/assets/rg_stubs.png" style="height:260px;display:block;margin:10px auto 0">
    </div>
  </div>
  <div class="cols c50" data-step="3">
    <div class="card" data-step="3">
      <h3>But your instinct is right</h3>
      <ul class="small">
        <li>If “degree” means “how many different stops am I joined to”, a self-loop gives the stop nothing, and a double link counts one neighbour twice.</li>
        <li>If you simply <b>delete</b> the loops and double links (the “erased” configuration model), degrees <b>do</b> change: each erased loop takes 2 from its stop; each double link collapsed to one link takes 1 from each end.</li>
        <li>That is why I <b>reject</b> non-simple graphs and redo them. Note 5 proves that the kept graphs have exactly the real degrees and are all equally likely.</li>
      </ul>
    </div>
    <div class="stack">
      <div class="card" data-step="4">
        <h3>The directed version (next, not in the talk)</h3>
        <p class="small">Each stop has in-stubs and out-stubs, and each out-stub is paired with a random in-stub: every stop keeps its links in and links out.</p>
        <p class="small" style="margin-top:6px"><b>A Nottingham subtlety:</b> 213 of the 2,474 links run both ways. A directed configuration model would scatter those two-way pairs at random, so almost no link would come out two-way. A fairer directed random model keeps two-way links two-way: it randomises the 213 two-way links and the 2,261 one-way links separately.</p>
      </div>
      <div class="card" data-step="4"><p class="small">In the deck: backup 12 has the undirected loop counts; slide 6's notes have an “if asked about direction” line.</p></div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note eighteen. Does the configuration model assume undirected? If directed, how does it change? And if undirected, won't self-loops technically change the degree?

**George:** [1] Yes, the version in the talk is undirected, like all the talk's maths. A directed version exists, and it's a next step. And self-loops: no, a self-loop doesn't change the degree, if you count degree as link ends. But it does reduce the number of distinct neighbours, which is why I only keep simple graphs.

**George:** [2] In the configuration model a stop's degree is its number of stubs, its link ends. A self-loop uses two of the same stop's stubs, so it adds two to that stop's degree. That's why the adjacency matrix has A v v equal to two: then the sum of a row is still k v. So stub matching keeps every degree exactly, as in note five.

**George:** [3] But your instinct is right. If degree means how many different stops I'm joined to, a self-loop gives the stop nothing, and a double link counts one neighbour twice. And if you simply delete the loops and double links, the erased configuration model, then degrees do change. Each erased loop takes two from its stop, and each double link collapsed to one link takes one from each end. That's why I reject non-simple graphs and redo them. Note five proves that the graphs I keep have exactly the real degrees, and are all equally likely.

**George:** [4] The directed version is next, not in the talk. Each stop has in-stubs and out-stubs, and each out-stub is paired with a random in-stub. That keeps every stop's links in and links out. There's a Nottingham subtlety: 213 of the 2,474 links run both ways. A directed configuration model would scatter those two-way pairs at random, so almost no link would come out two-way. A fairer directed random model keeps two-way links two-way: it randomises the 213 two-way links and the 2,261 one-way links separately.

**George:** [4] In the deck, backup twelve has the undirected loop counts, and slide six's notes have an "if asked about direction" line.

## Note 19 · Should the quotient graph come first?
eyebrow: Note 19 · Slide 9 and backup 14

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 19</div>
  <div class="q">“Should we prioritise the quotient graph over slide 6?”</div>
</div>
<div class="cols c50">
  <div class="stack">
    <div class="card navy" data-step="1">
      <h3>Your answer settled it</h3>
      <p>The quotient graph is built <b>from</b> the communities, so it has to come after them. It is in “what's next” (slide 9, under “Communities, further”) and on backup 14.</p>
    </div>
    <div class="swap">
      <div class="card" data-step="2-2">
        <h3>What it adds</h3>
        <ul class="small">
          <li>Each of the 34 communities becomes one vertex.</li>
          <li>Two communities are joined by a link weighted by the number of bus links between them, $e_{cd}$. Each community has a self-loop of weight $l_c$ for its inside links.</li>
          <li>The 108 bus links between communities become <b>61 weighted links</b>. The quotient graph has mean degree 3.6 and diameter 6.</li>
        </ul>
      </div>
      <div class="card" data-step="3">
        <h3>Proof that it has exactly the same modularity, 0.92</h3>
        <ul class="small">
          <li>A vertex's strength is $2l_c+\sum_{d\ne c}e_{cd}$, since the self-loop counts twice. That is $d_c$: each inside link has both ends in $c$, and each leaving link one.</li>
          <li>The total weight is $\sum_cl_c+\sum_{c\lt d}e_{cd}=m$: every link is counted once.</li>
          <li>So, with each vertex in its own group, the quotient graph's $Q$ is $\sum_c\left[l_c/m-(d_c/2m)^2\right]$, the same sum as before. $\blacksquare$</li>
        </ul>
      </div>
    </div>
  </div>
  <div class="stack">
    <div class="figure" data-step="2"><img src="../../deck/assets/quotient_bus.png" style="height:410px"><div class="cap">The quotient graph: 34 vertices, 61 edges.</div></div>
    <div class="card" data-step="4">
      <h3>What else it shows</h3>
      <ul class="small">
        <li>The city centre is its hub, with betweenness <b>0.40</b>.</li>
        <li>Merging any two neighbouring communities would lower $Q$: the best merge changes it by $-0.00008$. So the split can't be improved by merging two communities.</li>
        <li>It is the step Louvain repeats at each level (note 12).</li>
      </ul>
    </div>
  </div>
</div>
```

**Emma:** [0] Note nineteen: should we prioritise the quotient graph over the communities slide?

**George:** [1] Your answer settled it. The quotient graph is built from the communities, so it has to come after them. It's in what's next, on slide nine under "Communities, further", and on backup fourteen.

**George:** [2] What it adds, in case you're asked. Each of the 34 communities becomes one vertex. Two communities are joined by a link weighted by the number of bus links between them, e c d, and each community has a self-loop of weight l c for its inside links. The 108 bus links between communities become 61 weighted links. The quotient graph has mean degree 3.6, and diameter 6.

**George:** [3] The proof that it has exactly the same modularity, 0.92. A vertex's strength is two l c, plus the sum of its e c d, since the self-loop counts twice. That's exactly d c: each inside link has both ends in c, and each leaving link one. The total weight is the sum of the l c plus the sum of the e c d, which is m, because every link is counted once. So, with each vertex in its own group, the quotient graph's Q is the sum over c of l c over m, minus d c over two m, squared: the same sum as before.

**George:** [4] What else it shows: the city centre is its hub, with betweenness 0.40. Merging any two neighbouring communities would lower Q: the best merge changes it by minus 0.00008. So the split can't be improved by merging two communities. And it's the step Louvain repeats at each level, as in note twelve.

## Note 20 · A very short literature review
eyebrow: Note 20 · Slide 8

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 20</div>
  <div class="q">“A very, very high-level literature review of Louvain, then Newman and Girvan”</div>
</div>
<div class="stack">
  <div class="cols" style="grid-template-columns:repeat(4,1fr);height:auto">
    <div class="card" data-step="1"><p class="big" style="font-size:52px">2002</p><h3>Girvan and Newman</h3><p class="small">Find communities by repeatedly cutting the link with the highest betweenness.</p></div>
    <div class="card" data-step="1"><p class="big" style="font-size:52px">2004</p><h3>Newman and Girvan</h3><p class="small">Modularity $Q$, to score a split and choose where to stop cutting.</p></div>
    <div class="card" data-step="1"><p class="big" style="font-size:52px">2008</p><h3>Blondel et al. (Louvain)</h3><p class="small">Maximise $Q$ fast, greedily, at growing scales.</p></div>
    <div class="card" data-step="1"><p class="big" style="font-size:52px">2019</p><h3>Traag et al. (Leiden)</h3><p class="small">Fixes Louvain's flaw: it can return disconnected communities.</p></div>
  </div>
  <div class="cols c50" style="height:auto">
    <div class="card" data-step="2">
      <h3>The side branches</h3>
      <ul class="small">
        <li><b>Fortunato and Barthélemy (2007):</b> $Q$ cannot see small communities in big networks, the resolution limit (note 9).</li>
        <li><b>Leicht and Newman (2008):</b> directed modularity, used only for the direction check (notes 1 and 14).</li>
      </ul>
    </div>
    <div class="card navy" data-step="3">
      <p class="small" style="color:#F2EFE8">I checked all six references' details online (the table at the end of the answers sheet). That confirms each exists and is cited correctly; it is not a reading of the papers, and <b>NTU's rules need you to check every reference yourself</b>.</p>
    </div>
  </div>
</div>
```

**Emma:** [0] Note twenty: a very, very high-level literature review of Louvain, then Newman and Girvan.

**George:** [1] Done, as a strip of four cards on slide eight. In 2002, Girvan and Newman found communities by repeatedly cutting the link with the highest betweenness. In 2004, Newman and Girvan introduced modularity, Q, to score a split and choose where to stop cutting. In 2008, Blondel and colleagues' Louvain method maximised Q fast, greedily, at growing scales. And in 2019, Traag and colleagues' Leiden method fixed Louvain's flaw: that it can return disconnected communities.

**George:** [2] The side branches, in case you're asked. Fortunato and Barthélemy, in 2007, showed that Q cannot see small communities in big networks: the resolution limit from note nine. And directed modularity, from 2008, is used only for the direction check, in notes one and fourteen.

**George:** [3] I checked all six references' details online; the table is at the end of the answers sheet. That confirms each one exists and is cited correctly. It's not a reading of the papers, and NTU's rules need you to check every reference yourself.

## Note 21 · No dates on what's next
eyebrow: Note 21 · Slide 9

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 21</div>
  <div class="q">“We don't need date timelines on the what's next”</div>
</div>
<div class="cols c60">
  <div class="card" data-step="1">
    <h3>Done: slide 9 lists six next steps, with no dates</h3>
    <ol>
      <li>The walking layer.</li>
      <li>Waiting and transfer times.</li>
      <li>Communities, further: the quotient graph, census commuting zones and the directed case.</li>
      <li>Comparing splits (NMI and ARI).</li>
      <li>Random failures and closures.</li>
      <li>Proofs, written up for the report: the Poisson loop counts, the swap chain, the quotient graph's $Q$.</li>
    </ol>
  </div>
  <div class="card navy" data-step="2">
    <h3>The deadlines</h3>
    <p>Still in <code>HANDOVER.md</code>: the poster on <b>5 March</b>, the dissertation on <b>14 April</b>.</p>
  </div>
</div>
```

**Emma:** [0] Note twenty-one: we don't need date timelines on the what's next.

**George:** [1] Done. Slide nine lists six next steps, with no dates. One: the walking layer. Two: waiting and transfer times. Three: communities, further, meaning the quotient graph, the census commuting zones and the directed case. Four: comparing splits, with NMI and the adjusted Rand index. Five: random failures and closures. And six: the proofs, written up for the report: the Poisson loop counts, the swap chain, and the quotient graph's Q.

**George:** [2] The deadlines are still in the handover file: the poster on the fifth of March, and the dissertation on the fourteenth of April.

## Note 22 · Why no waiting or transfer time?
eyebrow: Note 22 · Slide 9

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 22</div>
  <div class="q">“Why is there no waiting or transfer time? Never mind, I see it's in the plan for January”</div>
</div>
<div class="swap">
  <div class="cols c50" data-step="1-3">
    <div class="stack">
      <div class="card navy" data-step="1">
        <h3>Right</h3>
        <p>It is the <b>second “next” step</b>, now without the date.</p>
      </div>
      <div class="card" data-step="2">
        <h3>The maths you'd use</h3>
        <p>If the gaps between buses are $H$ minutes and you turn up at a random time, your expected wait is</p>
        <div class="eq-big">$$\mathbb E[W]=\frac{\mathbb E[H^2]}{2\,\mathbb E[H]}=\frac{\mathbb E[H]}2\left(1+\mathrm{CV}^2\right),$$</div>
        <p class="small">where CV is the coefficient of variation of the gaps (standard deviation over mean).</p>
      </div>
    </div>
    <div class="card" data-step="3">
      <h3>Proof</h3>
      <ol class="small">
        <li>Over a long day, a gap of length $h$ covers a share of the time proportional to $h$.</li>
        <li>So the gap you land in has length $h$ with chance proportional to $h\,f(h)$, where $f$ is the distribution of gap lengths. Normalised, that is $h\,f(h)/\mathbb E[H]$: long gaps are over-represented, as you are more likely to arrive during one.</li>
        <li>Inside the gap you arrive at a uniform time, so you wait $h/2$ on average.</li>
        <li>Hence
          <div>$$\mathbb E[W]=\sum_h\frac{h\,f(h)}{\mathbb E[H]}\cdot\frac h2=\frac{\mathbb E[H^2]}{2\,\mathbb E[H]} .$$</div></li>
        <li>Using $\mathbb E[H^2]=\operatorname{Var}(H)+\mathbb E[H]^2$ gives the second form. $\blacksquare$</li>
      </ol>
    </div>
  </div>
  <div class="stack" data-step="4">
    <div class="cols c50" style="height:auto">
      <div class="card" data-step="4">
        <h3>Perfectly regular buses</h3>
        <p>$\mathrm{CV}=0$: you wait <b>half the gap</b>.</p>
      </div>
      <div class="card" data-step="4">
        <h3>Completely random buses</h3>
        <p class="small">Poisson arrivals, so exponential gaps, whose standard deviation equals their mean: $\mathrm{CV}=1$. You wait the <b>whole</b> average gap: the waiting-time (inspection) paradox.</p>
      </div>
    </div>
    <div class="card" data-step="5">
      <h3>In Nottingham (from the timetable)</h3>
      <table>
        <tr><th>Link</th><th class="num">Buses an hour</th><th class="num">Mean gap</th><th class="num">CV</th><th class="num">Expected wait</th><th class="num">If evenly spaced</th></tr>
        <tr><td>Turpin Ave → Newton Rd (2 routes)</td><td class="num">12</td><td class="num">4.97 min</td><td class="num">0.81</td><td class="num">4.1 min</td><td class="num">2.5 min</td></tr>
        <tr><td>Forest Rd → Huntingdon St (14 routes)</td><td class="num">35.8</td><td class="num">1.68 min</td><td class="num">0.45</td><td class="num">1.0 min</td><td class="num">0.84 min</td></tr>
      </table>
      <ul class="small" style="margin-top:8px">
        <li>On the first link two routes bunch together, so you wait 1.64 times as long as with even spacing. On busy links the median ratio is 1.09.</li>
        <li>The top ring-road stop has 65 buses a day in both directions together: about one every half hour each way, so a 15-minute average wait.</li>
        <li>Adding waits will pull betweenness towards the busy corridors.</li>
      </ul>
    </div>
  </div>
</div>
```

**Emma:** [0] Note twenty-two: why is there no waiting or transfer time? And then: never mind, I see it's in the plan.

**George:** [1] Right. It's the second next step, now without the date.

**George:** [2] Here's the maths you'd use, which is worth knowing for questions. If the gaps between buses are H minutes, and you turn up at a random time, your expected wait is the mean of H squared, over twice the mean of H. Equivalently, it's half the mean gap, times one plus the coefficient of variation squared, where the coefficient of variation is the standard deviation of the gaps over their mean.

**George:** [3] Proof. One: over a long day, a gap of length h covers a share of the time proportional to h. Two: so the gap you land in has length h with chance proportional to h times f of h, where f is the distribution of gap lengths. Normalised, that's h f of h over the mean of H. Long gaps are over-represented: you're more likely to arrive during one.

**George:** [3] Three: inside the gap you arrive at a uniform time, so you wait h over two on average. Four: hence the expected wait is the sum over h of h times f of h, over the mean of H, times h over two, which is the mean of H squared over twice the mean of H. Five: the mean of H squared is the variance plus the mean squared, which gives the second form.

**George:** [4] What it means: with perfectly regular buses, the coefficient of variation is nought, and you wait half the gap. With completely random buses, meaning Poisson arrivals, the gaps are exponential, whose standard deviation equals their mean, so the coefficient of variation is one. Then you wait the whole average gap. That's the waiting-time, or inspection, paradox.

**George:** [5] In Nottingham, from the timetable: Turpin Avenue to Newton Road has two routes and 12 buses an hour, with a mean gap of 4.97 minutes and a coefficient of variation of 0.81. So you wait 4.1 minutes on average, against 2.5 if they were evenly spaced. Forest Road to Huntingdon Street has 14 routes and 35.8 buses an hour: a mean gap of 1.68 minutes, a coefficient of variation of 0.45, and an expected wait of 1.0 minutes, against 0.84.

**George:** [5] On the first link the two routes bunch together, so you wait 1.64 times as long as you would with even spacing. On busy links, the median ratio is 1.09. The top ring-road stop has 65 buses a day in both directions together: about one every half hour each way, so a fifteen-minute average wait. Adding waits will pull betweenness towards the busy corridors.

## Note 23 · Why Poisson and not binomial?
eyebrow: Note 23 · Slide 3 and backup 11

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 23</div>
  <div class="q">“Explain to me, and add somewhere on the deck, why we use Poisson and not binomial”</div>
</div>
<div class="swap">
  <div class="cols c40" data-step="1-2">
    <div class="card navy" data-step="1">
      <h3>Short answer</h3>
      <p>The degree in a random graph <b>is</b> binomial in G(n, p), and hypergeometric in G(n, m).</p>
      <p style="margin-top:10px">With 1,963 possible neighbours, each with a tiny chance, it is indistinguishable from the Poisson with the same mean: they differ by at most <b>0.00015</b>.</p>
      <p style="margin-top:10px">The Poisson needs only one number, the mean.</p>
    </div>
    <div class="card" data-step="2">
      <h3>Proof of the limit, step by step</h3>
      <p class="small"><b>1.</b> In G(n, p) a stop is linked to each of the other $n-1$ stops independently with chance $p$:</p>
      <div>$$P(k)=\binom{n-1}{k}p^k(1-p)^{n-1-k}.$$</div>
      <p class="small"><b>2.</b> Keep the mean fixed, $\lambda=(n-1)p=2.519$, and let $n$ grow, so $p=\lambda/(n-1)$ shrinks.</p>
      <p class="small"><b>3.</b> Three pieces each tend to something simple:</p>
      <ul class="small">
        <li>$\binom{n-1}{k}p^k=\dfrac{(n-1)(n-2)\cdots(n-k)}{k!}\cdot\dfrac{\lambda^k}{(n-1)^k}\to\dfrac{\lambda^k}{k!}$: each of the $k$ factors over $n-1$ tends to 1;</li>
        <li>$(1-p)^{n-1}=\left(1-\frac{\lambda}{n-1}\right)^{n-1}\to e^{-\lambda}$, the definition of $e^{-\lambda}$ as a limit;</li>
        <li>$(1-p)^{-k}\to1$, because $p\to0$.</li>
      </ul>
      <p class="small"><b>4.</b> So $P(k)\to e^{-\lambda}\lambda^k/k!$: the “law of small numbers”, many independent rare chances add up to a Poisson.</p>
    </div>
  </div>
  <div class="stack" data-step="3">
    <div class="card" data-step="3">
      <h3>How close is it here? $n=1{,}964$, $p=0.0012834$</h3>
      <table>
        <tr><th style="text-transform:none">$k$</th><th class="num">0</th><th class="num">1</th><th class="num">2</th><th class="num">3</th><th class="num">4</th><th class="num">5</th><th class="num">6</th><th class="num">7</th></tr>
        <tr><td>Binomial</td><td class="num">0.0804</td><td class="num">0.2028</td><td class="num">0.2556</td><td class="num">0.2147</td><td class="num">0.1352</td><td class="num">0.0681</td><td class="num">0.0285</td><td class="num">0.0103</td></tr>
        <tr><td>Poisson</td><td class="num">0.0805</td><td class="num">0.2028</td><td class="num">0.2555</td><td class="num">0.2146</td><td class="num">0.1351</td><td class="num">0.0681</td><td class="num">0.0286</td><td class="num">0.0103</td></tr>
      </table>
      <p class="small" style="margin-top:8px">The largest difference is 0.00015. The exact G(n, m) law (hypergeometric) differs from the binomial by at most 0.00012. Variances: 2.514 (hypergeometric), 2.516 (binomial), 2.519 (Poisson).</p>
    </div>
    <div class="cols c60" style="height:auto">
      <div class="card" data-step="4">
        <h3>Why say Poisson</h3>
        <ol class="small">
          <li>One parameter: the mean, $2m/n$.</li>
          <li>It is what the literature calls this graph: the “Poisson random graph”.</li>
          <li>The theory (branching, the giant component, path lengths) is cleanest in the Poisson limit.</li>
          <li>Neither binomial nor Poisson is exact for G(n, m) anyway, and Poisson is the common limit of all three.</li>
          <li>A quick test: Poisson variance equals the mean, and Nottingham's variance is 0.94 against a mean of 2.52 (note 6).</li>
        </ol>
      </div>
      <div class="card navy" data-step="4"><p class="small" style="color:#F2EFE8">In the deck: slide 3 has a “Why Poisson, not binomial?” card with the formula; backup 11 has the limit, the table and these reasons.</p></div>
    </div>
  </div>
</div>
```

**Emma:** [0] Note twenty-three: explain why we use Poisson and not binomial, and add it somewhere on the deck.

**George:** [1] The degree in a random graph is binomial in G n p, and hypergeometric in G n m. But with 1,963 possible neighbours, each with a tiny chance, it's indistinguishable from the Poisson with the same mean: they differ by at most 0.00015. And the Poisson needs only one number, the mean.

**George:** [2] Here's the proof of the limit, step by step. One: in G n p, a given stop is linked to each of the other n minus one stops independently, with chance p. So its degree is binomial: the chance of k is n minus one choose k, times p to the k, times one minus p to the n minus one minus k.

**George:** [2] Two: keep the mean fixed, lambda equals n minus one times p, which is 2.519, and let n grow, so p, which is lambda over n minus one, shrinks. Three: three pieces each tend to something simple. n minus one choose k, times p to the k, is n minus one, times n minus two, down to n minus k, over k factorial, times lambda to the k over n minus one to the k. Each of the k factors over n minus one tends to one, so that piece tends to lambda to the k, over k factorial.

**George:** [2] Next, one minus p, to the n minus one, is one minus lambda over n minus one, to the n minus one, which tends to e to the minus lambda: that's the definition of e to the minus lambda as a limit. And one minus p, to the minus k, tends to one, because p tends to nought. Four: so the binomial tends to e to the minus lambda, times lambda to the k, over k factorial. That's the law of small numbers: many independent rare chances add up to a Poisson.

**George:** [3] How close is it here? With n equal to 1,964 and p equal to 0.0012834, the table compares the two, and the largest difference is 0.00015. The exact G n m law, the hypergeometric, differs from the binomial by at most 0.00012. And the variances are 2.514 for the hypergeometric, 2.516 for the binomial, and 2.519 for the Poisson.

**George:** [4] Why say Poisson? One: it has one parameter, the mean, two m over n. Two: it's what the literature calls this graph, the Poisson random graph. Three: the theory, branching, the giant component and path lengths, is cleanest in the Poisson limit. Four: neither binomial nor Poisson is exact for G n m anyway, and Poisson is the common limit of all three. And five: it gives a quick test. Poisson variance equals the mean, and Nottingham's variance is 0.94 against a mean of 2.52, which is note six. In the deck, slide three has a "Why Poisson, not binomial?" card with the formula, and backup eleven has the limit, the table and these reasons.

## Note 24 · The question list
eyebrow: Note 24 · Revision pack, section 6

```html
<div class="qcard" data-step="0-0">
  <div class="who">Your note 24</div>
  <div class="q">“Adjust the question list big time: they'll ask why the graph is how it is, why I looked into something, and ‘have you looked into...’, not trivia or proofs”</div>
</div>
<div class="cols c50">
  <div class="card navy" data-step="1">
    <h3>Done</h3>
    <p>Section 6 of <code>Revision pack.md</code> is rebuilt around the questions they will really ask, in four groups:</p>
    <ol style="margin-top:8px">
      <li>Why the graph looks the way it does</li>
      <li>Why I did it this way</li>
      <li>Have you looked at...?</li>
      <li>What it means</li>
    </ol>
  </div>
  <div class="card" data-step="2">
    <h3>What changed</h3>
    <ul>
      <li><b>42 questions</b> in the four groups. “Have you looked at...?” covers things in the plan, things deliberately left out, and things not yet considered.</li>
      <li>The counts of stops and links went, and so did derivations to perform on the spot.</li>
      <li>Each answer is 2–4 sentences you can say out loud, pointing to a backup slide where there is one.</li>
      <li>The question drill (podcast episode 8) is recorded from this bank.</li>
    </ul>
  </div>
</div>
```

**Emma:** [0] Note twenty-four: adjust the question list, big time. They'll ask why the graph is how it is, why I looked into something, and "have you looked into", not trivia or proofs.

**George:** [1] Done. Section six of the revision pack is rebuilt around the questions they'll really ask, in four groups: why the graph looks the way it does; why I did it this way; have you looked at; and what it means.

**George:** [2] There are 42 questions. "Have you looked at" covers things in the plan, things deliberately left out, and things not yet considered. The counts of stops and links went, and so did derivations to perform on the spot. Each answer is two to four sentences you can say out loud, pointing to a backup slide where there is one. And the question drill, podcast episode eight, is recorded from this bank.

## References and credits
eyebrow: Before you use any of this

```html
<div class="cols c55">
  <div class="card" data-step="1">
    <h3>The references: what was checked online</h3>
    <p class="small">Each reference's details (authors, year, title, journal, volume, pages) were checked by web search on 6 December against a publisher's or an index's record. That confirms each exists and is cited correctly. <b>It is not a reading of the papers.</b></p>
    <p class="small" style="margin-top:6px">Blondel et al. 2008 · Brandes 2001 · Callaway et al. 2000 · Cohen et al. 2000 · Danon et al. 2005 · Erdős and Rényi 1959 · Fortunato and Barthélemy 2007 · Fosdick et al. 2018 · Freeman 1977 · Girvan and Newman 2002 · Hubert and Arabie 1985 · Leicht and Newman 2008 · Molloy and Reed 1995 · Newman and Girvan 2004 · Traag et al. 2019 · van der Hofstad 2017 · von Ferber et al. 2009 · Watts and Strogatz 1998.</p>
    <ul class="small" style="margin-top:6px">
      <li><b>Norris (1997), Theorem 1.8.3: only partly checked.</b> Check the theorem's statement in the book.</li>
      <li>Danon et al.: arXiv and journal-style citations order the authors differently; check the published PDF.</li>
      <li>van der Hofstad: copyright 2017; some lists give 2016.</li>
      <li>Brandes and Norris are in the answers sheet only, not on the slides. Havel–Hakimi names an idea; no reference is cited for it.</li>
    </ul>
  </div>
  <div class="stack">
    <div class="card navy" data-step="2">
      <h3>NTU's rules</h3>
      <p>Check <b>every reference yourself</b>, because AI tools can invent citations, and hand in the <b>AI usage form</b> with every submission.</p>
    </div>
    <div class="card" data-step="3">
      <h3>Credits</h3>
      <p class="small">Timetable: Nottingham City Transport's open GTFS feed (Wednesday 25 November 2026). Maps and walking paths: © OpenStreetMap contributors (ODbL). Census: ONS, Open Government Licence v3.0; contains OS data © Crown copyright and database right.</p>
      <p class="small" style="margin-top:6px">Voices made with Kyutai's Pocket TTS (CC BY 4.0): ‘anna’ from the VCTK corpus (University of Edinburgh, CC BY 4.0) and ‘stuart_bell’ from Voice-Zero (CC0).</p>
    </div>
  </div>
</div>
```

**George:** [1] One last thing before you use any of this. Every reference in these answers was checked by web search, against a publisher's or an index's record: authors, year, title, journal, volume and pages. That confirms each one exists and is cited correctly, but it isn't a reading of the papers. One is only partly checked: theorem 1.8.3 in Norris's book, so check its statement in the book. Danon and colleagues' authors appear in a different order on arXiv, so check the published PDF. And van der Hofstad's book is dated 2017, though some lists give 2016.

**Emma:** [2] And NTU's rules: check every reference yourself, because AI tools can invent citations, and hand in the AI usage form with every submission.

**Emma:** [3] The credits are on the screen. Good luck on Monday.
