param(
  [string]$Base = 'https://jjcrofts77.github.io/LSSlides/',
  [string]$Dest = 'D:\Claude\University\2026-27\MATH30451 Linear Systems\29 Lecture Slides (GitHub)',
  [int[]]$Lectures = 1..20,
  [switch]$SkipPdf
)
# Saves the Linear Systems reveal.js slide decks (public GitHub Pages site):
#   site\  = the HTML pages + their relative assets (open site\LSLn.html offline)
#   Lecture NN.pdf = each deck printed via headless Edge (?print-pdf) so the maths is rendered
$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
$site = Join-Path $Dest 'site'
New-Item -ItemType Directory -Force -Path $site | Out-Null
$baseUri = [Uri]$Base
$got = @{}

function Save-Url([Uri]$u) {
  $abs = $u.GetLeftPart([UriPartial]::Path)
  if (-not $abs.StartsWith($Base) -or $got.ContainsKey($abs)) { return $null }
  $rel = [Uri]::UnescapeDataString($abs.Substring($Base.Length)) -replace '/', '\'
  $out = [IO.Path]::GetFullPath((Join-Path $site $rel))
  if (-not $out.StartsWith([IO.Path]::GetFullPath($site) + '\')) { return $null }
  New-Item -ItemType Directory -Force -Path (Split-Path $out) | Out-Null
  try { Invoke-WebRequest -UseBasicParsing -Uri $abs -OutFile $out } catch { Write-Output "  missing: $abs ($($_.Exception.Message))"; $got[$abs] = $null; return $null }
  $got[$abs] = $out
  return $out
}

foreach ($i in $Lectures) {
  $page = [Uri]::new($baseUri, "LSL$i.html")
  $file = Save-Url $page
  if (-not $file) { Write-Output "LSL$i.html: not found"; continue }
  $html = [IO.File]::ReadAllText($file)
  $refs = [regex]::Matches($html, '(?i)(?:src|href|data-src|data-background-image)="([^"#]+)"') | ForEach-Object { $_.Groups[1].Value } |
    Where-Object { $_ -notmatch '^(?i)(https?:|//|mailto:|data:|javascript:)' } | Sort-Object -Unique
  foreach ($r in $refs) {
    $saved = Save-Url ([Uri]::new($page, $r))
    if ($saved -and $saved -match '\.css$') {   # one level of url(...) inside stylesheets (fonts, images)
      $css = [IO.File]::ReadAllText($saved); $cssUri = [Uri]::new($page, $r)
      [regex]::Matches($css, 'url\(\s*[''"]?([^''")]+)[''"]?\s*\)') | ForEach-Object { $_.Groups[1].Value } |
        Where-Object { $_ -notmatch '^(?i)(https?:|//|data:)' } | Sort-Object -Unique | ForEach-Object { [void](Save-Url ([Uri]::new($cssUri, $_))) }
    }
  }
  Write-Output ("LSL{0}.html saved ({1} assets so far)" -f $i, $got.Count)
}

if (-not $SkipPdf) {
  # Headless Edge driven over the DevTools protocol: load ?print-pdf, wait until reveal.js has built its
  # print pages and KaTeX has rendered, then Page.printToPDF. (--print-to-pdf alone prints too early.)
  $edge = @("${env:ProgramFiles(x86)}\Microsoft\Edge\Application\msedge.exe", "$env:ProgramFiles\Microsoft\Edge\Application\msedge.exe") | Where-Object { Test-Path $_ } | Select-Object -First 1
  $profileDir = Join-Path $env:TEMP 'ls-slides-edge-profile'
  $port = 9333
  $proc = Start-Process -FilePath $edge -PassThru -WindowStyle Hidden -ArgumentList @('--headless=new', '--disable-gpu',
    "--remote-debugging-port=$port", "--user-data-dir=`"$profileDir`"", 'about:blank')
  try {
    $target = $null
    for ($t = 0; $t -lt 40 -and -not $target; $t++) {
      Start-Sleep -Milliseconds 500
      try { $target = (Invoke-RestMethod "http://127.0.0.1:$port/json/list") | Where-Object type -eq 'page' | Select-Object -First 1 } catch {}
    }
    if (-not $target) { throw 'Edge DevTools endpoint did not come up' }
    $ws = New-Object System.Net.WebSockets.ClientWebSocket
    $ws.Options.KeepAliveInterval = [TimeSpan]::FromSeconds(30)
    $ws.ConnectAsync([Uri]$target.webSocketDebuggerUrl, [Threading.CancellationToken]::None).Wait()
    $script:cdpId = 0
    function Invoke-Cdp([string]$method, $params = @{}) {
      $script:cdpId++; $id = $script:cdpId
      $msg = [Text.Encoding]::UTF8.GetBytes((@{ id = $id; method = $method; params = $params } | ConvertTo-Json -Depth 10 -Compress))
      $ws.SendAsync([ArraySegment[byte]]::new($msg), 'Text', $true, [Threading.CancellationToken]::None).Wait()
      $buf = New-Object byte[] 1048576
      while ($true) {
        $ms = New-Object IO.MemoryStream
        do { $r = $ws.ReceiveAsync([ArraySegment[byte]]::new($buf), [Threading.CancellationToken]::None).Result; $ms.Write($buf, 0, $r.Count) } while (-not $r.EndOfMessage)
        $text = [Text.Encoding]::UTF8.GetString($ms.ToArray())
        if ($text -match ('^\{"id":' + $id + '[,}]')) {
          $resp = $text | ConvertFrom-Json
          if ($resp.error) { throw "$method failed: $($resp.error.message)" }
          return $resp.result
        }
      }
    }
    [void](Invoke-Cdp 'Page.enable')
    # The site pairs reveal.js 4.3.1 JS with a 2015 (v3) reveal.css that has no print-pdf rules, so every deck
    # printed as one page. Inject just the print-pdf rules from the matching 4.3.1 stylesheet before printing.
    $css431 = (Invoke-WebRequest -UseBasicParsing 'https://cdn.jsdelivr.net/npm/reveal.js@4.3.1/dist/reveal.css').Content
    $printCss = (($css431 -split '\}') | Where-Object { $_ -match 'print-pdf' -and $_ -notmatch ':not\(\.print-pdf\)' -and $_ -notmatch '@media' } | ForEach-Object { $_.Trim() + '}' }) -join "`n"
    $printCss += "`nhtml.print-pdf .reveal .slides .pdf-page:last-child{page-break-after:auto!important;break-after:auto!important}"
    $injectJs = "(() => { const s = document.createElement('style'); s.textContent = " + ($printCss | ConvertTo-Json) + "; document.head.appendChild(s); const slides = document.querySelector('.reveal .slides'); const all = [...document.querySelectorAll('.pdf-page')]; const real = all.filter(p => [...p.children].some(c => !c.classList.contains('pdf-page'))); real.forEach(p => slides.appendChild(p)); all.filter(p => !real.includes(p)).forEach(p => p.remove()); return real.length; })()"
    # Each deck calls Reveal.initialize twice; the second print setup nests the first set of .pdf-page
    # elements inside one page (so only page 1 printed) and leaves empty shells. Flatten: keep the pages
    # that hold a slide, move them to be direct children of .slides in order, drop the rest.
    $readyJs = "!!(window.Reveal && Reveal.isReady && Reveal.isReady() && document.querySelectorAll('.pdf-page').length > 0 && document.fonts.status === 'loaded')"
    foreach ($i in $Lectures) {
      $pdf = Join-Path $Dest ('Lecture {0:D2}.pdf' -f $i)
      [void](Invoke-Cdp 'Page.navigate' @{ url = "$($Base)LSL$i.html?print-pdf&pdfSeparateFragments=false" })
      # Ready = reveal reports ready AND the layout signature (pages / non-empty pages / KaTeX nodes) is unchanged
      # for 3 consecutive checks, because the deck's second Reveal.initialize rebuilds the print layout later.
      $ok = $false; $last = ''; $same = 0
      for ($t = 0; $t -lt 80 -and -not $ok; $t++) {
        Start-Sleep -Milliseconds 750
        try {
          $sig = (Invoke-Cdp 'Runtime.evaluate' @{ expression = "($readyJs) ? [document.querySelectorAll('.pdf-page').length, [...document.querySelectorAll('.pdf-page')].filter(p => p.children.length).length, document.querySelectorAll('.katex').length].join(':') : ''"; returnByValue = $true }).result.value
          if ($sig -and $sig -eq $last) { $same++ } else { $same = 0 }
          $last = $sig; $ok = $same -ge 3
        } catch {}
      }
      if (-not $ok) { Write-Output "Lecture ${i}: page never became ready - skipped"; continue }
      Start-Sleep -Milliseconds 1500   # let KaTeX / images settle
      $pages = (Invoke-Cdp 'Runtime.evaluate' @{ expression = $injectJs; returnByValue = $true }).result.value
      Start-Sleep -Milliseconds 500
      $res = Invoke-Cdp 'Page.printToPDF' @{ printBackground = $true; preferCSSPageSize = $true; displayHeaderFooter = $false }
      [IO.File]::WriteAllBytes($pdf, [Convert]::FromBase64String($res.data))
      Write-Output ('Lecture {0:D2}.pdf {1} pages {2:N0} KB' -f $i, $pages, ((Get-Item $pdf).Length / 1KB))
    }
    $ws.Dispose()
  } finally {
    if ($proc -and -not $proc.HasExited) { Stop-Process -Id $proc.Id -Force -ErrorAction SilentlyContinue }
    Get-CimInstance Win32_Process -Filter "Name='msedge.exe'" | Where-Object { $_.CommandLine -like "*ls-slides-edge-profile*" } | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }
    Start-Sleep -Milliseconds 500
    Remove-Item $profileDir -Recurse -Force -ErrorAction SilentlyContinue
  }
}
