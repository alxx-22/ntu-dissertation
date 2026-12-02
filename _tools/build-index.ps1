param(
  [string]$Root = 'D:\Claude\University\2026-27',
  [string]$PdfToText = 'C:\Program Files\Git\mingw64\bin\pdftotext.exe'
)
# Builds: _text\ (plain-text copy of every document, mirroring the folder tree),
#         <module>\_index.md (items grouped by category, with links), and README.md at the root.
Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
$utf8 = New-Object System.Text.UTF8Encoding($false)
$textRoot = Join-Path $Root '_text'

function Tidy([string]$p) { (($p -split '/') | ForEach-Object { $_.Trim().TrimEnd('.').Trim() }) -join '\' }
function Decode([string]$s) { [System.Net.WebUtility]::HtmlDecode($s) }

function ZipXmlText([string]$file, [string]$pattern, [string]$tTag, [string]$pTag, [string]$label) {
  $z = [IO.Compression.ZipFile]::OpenRead($file)
  try {
    $parts = $z.Entries | Where-Object { $_.FullName -match $pattern } |
      Sort-Object { [int]([regex]::Match($_.FullName, '(\d+)\.xml$').Groups[1].Value + '0') / 10 }
    $sb = New-Object System.Text.StringBuilder
    foreach ($p in $parts) {
      $r = New-Object IO.StreamReader($p.Open()); $xml = $r.ReadToEnd(); $r.Close()
      if ($label) { [void]$sb.AppendLine("----- $label $([regex]::Match($p.FullName, '(\d+)\.xml$').Groups[1].Value) -----") }
      foreach ($para in ($xml -split "</${pTag}>")) {
        $t = ([regex]::Matches($para, "<${tTag}(?: [^>]*)?>([^<]*)</${tTag}>") | ForEach-Object { $_.Groups[1].Value }) -join ''
        if ($t.Trim()) { [void]$sb.AppendLine((Decode $t)) }
      }
    }
    $sb.ToString()
  } finally { $z.Dispose() }
}

function HtmlText([string]$file) {
  $h = [IO.File]::ReadAllText($file)
  $h = [regex]::Replace($h, '(?is)<(script|style)[^>]*>.*?</\1>', '')
  $h = [regex]::Replace($h, '(?i)<(br|/p|/div|/li|/h\d|/tr)[^>]*>', "`n")
  $h = [regex]::Replace($h, '<[^>]+>', '')
  $h = Decode $h
  (($h -split "`n") | ForEach-Object { $_.Trim() } | Where-Object { $_ }) -join "`n"
}

function Extract([IO.FileInfo]$f) {
  $rel = $f.FullName.Substring($Root.Length + 1)
  $out = Join-Path $textRoot ($rel + '.txt')
  New-Item -ItemType Directory -Force -Path (Split-Path $out) | Out-Null
  try {
    switch ($f.Extension.ToLower()) {
      '.pdf'  { & $PdfToText -layout -enc UTF-8 $f.FullName $out 2>$null; if (-not (Test-Path $out)) { return $null } }
      '.docx' { [IO.File]::WriteAllText($out, (ZipXmlText $f.FullName '^word/document\.xml$' 'w:t' 'w:p' ''), $utf8) }
      '.pptx' { [IO.File]::WriteAllText($out, (ZipXmlText $f.FullName '^ppt/slides/slide\d+\.xml$' 'a:t' 'a:p' 'Slide'), $utf8) }
      { $_ -in '.html', '.htm' } { [IO.File]::WriteAllText($out, (HtmlText $f.FullName), $utf8) }
      { $_ -in '.m', '.tex', '.txt', '.csv' } { Copy-Item -LiteralPath $f.FullName $out -Force }
      default { return $null }
    }
    return $out
  } catch { return $null }
}

function Category($item) {
  $s = "$($item.section) | $($item.title) | $($item.savedPath)"
  if ($s -match '(?i)past paper|practice paper|mock|exam revision|summer exam|specimen') { return '3 Practice & past papers' }
  if ($s -match '(?i)assessment|coursework|grading|dissertation|poster|presentation|declaration|cover sheet|template') { return '4 Assessment & coursework' }
  if ($s -match '(?i)seminar|example sheet|problem ?sheet|activit|worked solution|exercise|\bEx\d|revision sheet') { return '2 Seminar & example sheets' }
  if ($s -match '(?i)lecture|slides|notes|handout|extras|week \d|chapter|introduction|review|teaching material|course material|laplace|NADS_L') { return '1 Lecture material' }
  return '5 Module info & admin'
}

function Link([string]$text, [string]$target) { if ($target) { "[$($text -replace '[\[\]|]', ' ')](<$target>)" } else { $text -replace '\|', '/' } }

$manifest = (Get-Content -Raw -Encoding UTF8 (Join-Path $Root '_manifest.json') | ConvertFrom-Json).items
$modules = $manifest | Group-Object module
$summary = @()
foreach ($m in $modules) {
  $folder = (Tidy ($m.Name -replace '[<>:"/\\|?*]', ' '))
  $modDir = Join-Path $Root $folder
  $orgId = ($m.Group | Where-Object orgUnitId | Select-Object -First 1).orgUnitId
  $files = @($m.Group | Where-Object { $_.savedPath -and -not $_.duplicateOf } | ForEach-Object {
    $abs = Join-Path $Root (Tidy $_.savedPath)
    $txt = if (Test-Path -LiteralPath $abs) { Extract (Get-Item -LiteralPath $abs) } else { $null }
    [pscustomobject]@{ item = $_; abs = $abs; txt = $txt; cat = (Category $_) }
  })
  # Files added outside the NOW download (e.g. Linear Systems slides saved from GitHub) - anything on disk in the
  # module folder that the manifest doesn't know about. reveal.js 'site\' asset folders are skipped.
  $known = @{}; $files | ForEach-Object { $known[$_.abs.ToLower()] = $true }
  $extras = @(Get-ChildItem -LiteralPath $modDir -Recurse -File | Where-Object {
      $_.Name -ne '_index.md' -and $_.FullName -notmatch '\\site\\' -and -not $known.ContainsKey($_.FullName.ToLower()) } | ForEach-Object {
    $item = [pscustomobject]@{ section = ($_.Directory.Name -replace '^\d+\s+', ''); title = $_.BaseName; kind = 'extra'; savedPath = $null; viewUrl = $null; foundOn = $null }
    [pscustomobject]@{ item = $item; abs = $_.FullName; txt = (Extract $_); cat = (Category $item) }
  })
  $files = @(@($files) + $extras | Sort-Object abs)
  $links = @($m.Group | Where-Object { $_.kind -in 'link', 'external-link' })
  $errors = @($m.Group | Where-Object error)

  $md = New-Object System.Text.StringBuilder
  [void]$md.AppendLine("# $($m.Name)")
  [void]$md.AppendLine()
  [void]$md.AppendLine("Source: [NOW learning room](https://now.ntu.ac.uk/d2l/home/$orgId) | downloaded $(Get-Date -Format 'yyyy-MM-dd') | $($files.Count) files")
  [void]$md.AppendLine()
  if (Test-Path -LiteralPath (Join-Path $modDir '_question-map.md')) { [void]$md.AppendLine('**Seminar / example-sheet questions to lecture pages:** see [_question-map.md](<_question-map.md>)'); [void]$md.AppendLine() }
  [void]$md.AppendLine('Columns: **File** opens the original; **Text** is the extracted plain text (for searching), or *scan/images* where the file is handwritten/scanned or its maths is in images, so it must be read visually; **NOW** opens the item on NOW.')
  foreach ($g in ($files | Group-Object cat | Sort-Object Name)) {
    [void]$md.AppendLine(); [void]$md.AppendLine("## $($g.Name.Substring(2)) ($($g.Count))"); [void]$md.AppendLine()
    [void]$md.AppendLine('| Section | Item | File | Text | NOW |'); [void]$md.AppendLine('|---|---|---|---|---|')
    foreach ($f in $g.Group) {
      $relFile = $f.abs.Substring($modDir.Length + 1) -replace '\\', '/'
      $relTxt = if ($f.txt) { '../' + ($f.txt.Substring($Root.Length + 1) -replace '\\', '/') } else { $null }
      $scan = $f.txt -and $f.abs -match '\.(pdf|pptx)$' -and (Get-Item -LiteralPath $f.txt).Length -lt 400
      $sec = ($f.item.section -replace '\|', '/')
      $title = $f.item.title; if ($f.item.kind -eq 'linked-file') { $title = "$title (linked from: $($f.item.foundOn))" }
      $ext = [IO.Path]::GetExtension($f.abs).TrimStart('.')
      [void]$md.AppendLine("| $sec | $($title -replace '\|', '/') | $(Link $ext $relFile) | $(if ($scan) { 'scan/images' } elseif ($relTxt) { Link 'txt' $relTxt } else { '-' }) | $(if ($f.item.viewUrl) { Link 'open' $f.item.viewUrl } else { '-' }) |")
    }
  }
  if ($links.Count) {
    [void]$md.AppendLine(); [void]$md.AppendLine("## Links to other sites (not downloaded) ($($links.Count))"); [void]$md.AppendLine()
    foreach ($l in $links) { [void]$md.AppendLine("- $(Link $l.title $l.sourceUrl) - $($l.section)$(if ($l.foundOn) { " (on page: $($l.foundOn))" })") }
  }
  if ($errors.Count) {
    [void]$md.AppendLine(); [void]$md.AppendLine('## Failed downloads'); [void]$md.AppendLine()
    foreach ($e in $errors) { [void]$md.AppendLine("- $($e.title): $($e.error)") }
  }
  [IO.File]::WriteAllText((Join-Path $modDir '_index.md'), $md.ToString(), $utf8)
  $counts = $files | Group-Object cat
  $summary += [pscustomobject]@{ Module = $m.Name; Folder = $folder; Files = $files.Count
    Lecture = ($counts | Where-Object Name -like '1*').Count; Seminar = ($counts | Where-Object Name -like '2*').Count
    Papers = ($counts | Where-Object Name -like '3*').Count; Assessment = ($counts | Where-Object Name -like '4*').Count
    Text = @($files | Where-Object txt).Count; Links = $links.Count }
}
Remove-Item (Join-Path $Root '_tools-summary.json') -ErrorAction SilentlyContinue
$summary | ConvertTo-Json | Set-Content -Encoding UTF8 (Join-Path $Root '_summary.json')
$summary | Format-Table -AutoSize | Out-String -Width 200
