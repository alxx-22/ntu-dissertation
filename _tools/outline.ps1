param(
  [Parameter(Mandatory)][string]$Module,          # module folder name (wildcards ok)
  [string]$Include = '.',                        # regex on relative file path: which documents to outline
  [string]$Exclude = '^$',
  [int]$Lines = 2,                               # heading lines to show per page
  [int]$Width = 90,
  [string]$Root = 'D:\Claude\University\2026-27'
)
# Compact page-by-page outline (page number + heading lines) from _text\...\*.pages.json.
# Running headers/footers (lines repeated on >35% of a document's pages) are dropped so the slide/section title shows.
$modDir = Get-ChildItem -LiteralPath (Join-Path $Root '_text') -Directory | Where-Object Name -like $Module | Select-Object -First 1
Get-ChildItem -LiteralPath $modDir.FullName -Recurse -Filter '*.pages.json' | Sort-Object FullName | ForEach-Object {
  $rel = $_.FullName.Substring($modDir.FullName.Length + 1) -replace '\.pages\.json$', ''
  if ($rel -notmatch $Include -or $rel -match $Exclude) { return }
  $pages = @((Get-Content -Raw -Encoding UTF8 -LiteralPath $_.FullName | ConvertFrom-Json) | ForEach-Object { $_ })
  $norm = { param($l) ($l -replace '\d+', '#' -replace '\s+', ' ').Trim().ToLower() }
  $freq = @{}
  foreach ($p in $pages) { foreach ($l in (@($p.text -split "`n") | ForEach-Object { & $norm $_ } | Select-Object -Unique)) { $freq[$l] = 1 + $freq[$l] } }
  $limit = [Math]::Max(2, [Math]::Ceiling($pages.Count * 0.35))
  "## $rel  ($($pages.Count) p)"
  foreach ($p in $pages) {
    if ($p.src -eq 'image') { '{0,3}: [handwritten/image - view]' -f $p.page; continue }
    $keep = @($p.text -split "`n" | Where-Object { $_.Trim().Length -gt 2 -and $freq[(& $norm $_)] -lt $limit -or $pages.Count -lt 4 } | Select-Object -First $Lines)
    $h = ($keep | ForEach-Object { $_.Trim() }) -join ' // '
    if ($h.Length -gt $Width) { $h = $h.Substring(0, $Width) }
    '{0,3}: {1}{2}' -f $p.page, $h, $(if ($p.src -eq 'ocr') { ' [ocr]' } else { '' })
  }
}
