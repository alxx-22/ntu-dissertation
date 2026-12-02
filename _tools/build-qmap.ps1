param(
  [string]$Root = 'D:\Claude\University\2026-27',
  [string]$SrcDir = (Join-Path $PSScriptRoot 'qmaps')
)
# Builds <module>\_question-map.md from _tools\qmaps\<file>.md.
# Source format:
#   line 1:  <!-- module: <module folder name> -->
#   a files block:   <!-- files
#                    KEY = Display name | relative/path/from/module/folder.pdf
#                    -->
#   then markdown in which {KEY p5}, {KEY p5-9} and {KEY} become links that open the PDF at that page.
# Unknown keys are left visible as **{KEY?}** so mistakes stand out.
$utf8 = New-Object System.Text.UTF8Encoding($false)
Get-ChildItem -LiteralPath $SrcDir -Filter '*.md' | ForEach-Object {
  $src = [IO.File]::ReadAllText($_.FullName, [Text.Encoding]::UTF8)
  $module = [regex]::Match($src, '<!--\s*module:\s*(.+?)\s*-->').Groups[1].Value
  $modDir = Join-Path $Root $module
  if (-not (Test-Path -LiteralPath $modDir)) { Write-Output "skip $($_.Name): no folder '$module'"; return }
  $files = @{}; $segs = @{}
  $block = [regex]::Match($src, '(?s)<!--\s*files\s*(.*?)-->').Groups[1].Value
  foreach ($line in ($block -split "`n")) {
    # KEY[lo-hi] = Name | path  -> a document split over several PDFs with continuous printed page numbers;
    # {KEY p20} opens whichever PDF holds printed page 20, at the right page.
    if ($line -match '^\s*([A-Za-z0-9_]+)\[(\d+)-(\d+)\]\s*=\s*(.+?)\s*\|\s*(.+?)\s*$') {
      if (-not $segs.ContainsKey($Matches[1])) { $segs[$Matches[1]] = @() }
      $segs[$Matches[1]] += @{ lo = [int]$Matches[2]; hi = [int]$Matches[3]; name = $Matches[4]; path = $Matches[5] }
      $files[$Matches[1]] = @{ name = $Matches[4]; path = $Matches[5] }
    }
    elseif ($line -match '^\s*([A-Za-z0-9_]+)\s*=\s*(.+?)\s*\|\s*(.+?)\s*$') { $files[$Matches[1]] = @{ name = $Matches[2]; path = $Matches[3] } }
  }
  foreach ($k in $segs.Keys) { foreach ($s in $segs[$k]) { if (-not (Test-Path -LiteralPath (Join-Path $modDir $s.path))) { Write-Output "  missing segment file: $($s.path)" } } }
  $missing = @($files.Keys | Where-Object { $files[$_].path -notmatch '^https?://' -and -not (Test-Path -LiteralPath (Join-Path $modDir $files[$_].path)) })
  $body = [regex]::Replace($src, '(?s)<!--.*?-->\s*', '')
  $body = [regex]::Replace($body, '\{([A-Za-z0-9_]+)(?:\s+p(\d+)(?:\s*[-\u2013]\s*(\d+))?)?\}', {
    param($m)
    $k = $m.Groups[1].Value
    if (-not $files.ContainsKey($k)) { return "**{$k?}**" }
    $f = $files[$k]; $p = $m.Groups[2].Value; $q = $m.Groups[3].Value
    $label = $f.name + $(if ($p) { ' p' + $p + $(if ($q) { [string][char]0x2013 + $q } else { '' }) } else { '' })
    if ($segs.ContainsKey($k)) {
      $s = if ($p) { $segs[$k] | Where-Object { [int]$p -ge $_.lo -and [int]$p -le $_.hi } | Select-Object -First 1 } else { $segs[$k][0] }
      if (-not $s) { return "**{$k p$p?}**" }
      $pp = if ($p) { [int]$p - $s.lo + 1 } else { 1 }
      return "[$label](<$(($s.path -replace '\\', '/'))#page=$pp>)"
    }
    $href = if ($f.path -match '^https?://') { $f.path } else { ($f.path -replace '\\', '/') + $(if ($p) { '#page=' + $p } else { '' }) }
    "[$label](<$href>)"
  })
  $stamp = "`n`n---`n*Generated $(Get-Date -Format 'yyyy-MM-dd') from ``_tools\qmaps\$($_.Name)`` by ``build-qmap.ps1``. Page numbers are PDF pages; links open the file at that page in Edge/Chrome.*`n"
  [IO.File]::WriteAllText((Join-Path $modDir '_question-map.md'), $body.TrimEnd() + $stamp, $utf8)
  $unknown = ([regex]::Matches($body, '\*\*\{([A-Za-z0-9_]+)\?\}\*\*') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique) -join ', '
  Write-Output ("{0}: written; links={1}{2}{3}" -f $module, ([regex]::Matches($body, '\]\(<').Count),
    $(if ($unknown) { "; UNKNOWN KEYS: $unknown" } else { '' }), $(if ($missing) { "; MISSING FILES: $($missing -join ', ')" } else { '' }))
}
