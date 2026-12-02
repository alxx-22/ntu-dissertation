param(
  [string]$Root = 'D:\Claude\University\2026-27',
  [string[]]$Modules = @('MATH30461*', 'MATH30451*', 'MATH30421*', 'MATH30411*'),
  [string]$PdfToText = 'C:\Program Files\Git\mingw64\bin\pdftotext.exe',
  [switch]$Force
)
# Per-page text for every PDF/PPTX/DOCX in the given modules -> _text\<rel path>.pages.json
#   [{ page, text, src }]  src = 'text' (embedded text), 'ocr' (Windows OCR of a scanned page),
#                          'image' (handwritten / no readable text: must be looked at visually)
# Used to build the lecture outlines and seminar-question maps.
Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
$utf8 = New-Object System.Text.UTF8Encoding($false)
$pdfPages = Join-Path $PSScriptRoot 'pdf-pages.ps1'
$minChars = 40

function Clean([string]$s) { ($s -replace '[ \t]+', ' ' -split "`n" | ForEach-Object { $_.Trim() } | Where-Object { $_ }) -join "`n" }

function PptxSlides([string]$file) {
  $z = [IO.Compression.ZipFile]::OpenRead($file)
  try {
    $z.Entries | Where-Object { $_.FullName -match '^ppt/slides/slide(\d+)\.xml$' } | Sort-Object { [int]([regex]::Match($_.FullName, '(\d+)\.xml$').Groups[1].Value) } | ForEach-Object {
      $r = New-Object IO.StreamReader($_.Open()); $xml = $r.ReadToEnd(); $r.Close()
      $paras = foreach ($para in ($xml -split '</a:p>')) { (([regex]::Matches($para, '<a:t(?: [^>]*)?>([^<]*)</a:t>') | ForEach-Object { $_.Groups[1].Value }) -join '') }
      $pics = ([regex]::Matches($xml, '<p:pic>')).Count
      $t = [System.Net.WebUtility]::HtmlDecode((($paras | Where-Object { $_.Trim() }) -join "`n"))
      [pscustomobject]@{ page = [int]([regex]::Match($_.FullName, '(\d+)\.xml$').Groups[1].Value); text = $t; src = $(if ($t.Length -lt $minChars -and $pics) { 'image' } else { 'text' }) }
    }
  } finally { $z.Dispose() }
}

$docs = foreach ($m in $Modules) { Get-ChildItem -LiteralPath $Root -Directory | Where-Object Name -like $m | ForEach-Object { Get-ChildItem -LiteralPath $_.FullName -Recurse -File -Include *.pdf, *.pptx, *.docx | Where-Object { $_.FullName -notmatch '\\site\\' } } }
foreach ($f in $docs) {
  $rel = $f.FullName.Substring($Root.Length + 1)
  $out = Join-Path $Root ('_text\' + $rel + '.pages.json')
  if ((Test-Path -LiteralPath $out) -and -not $Force) { continue }
  New-Item -ItemType Directory -Force -Path (Split-Path $out) | Out-Null
  $pages = @()
  switch ($f.Extension.ToLower()) {
    '.pdf' {
      $all = (& $PdfToText -enc UTF-8 -layout $f.FullName - 2>$null | Out-String)
      $split = $all -split "`f"
      if ($split.Count -gt 1) { $split = $split[0..($split.Count - 2)] }
      $n = 0; $pages = @(foreach ($s in $split) { $n++; [pscustomobject]@{ page = $n; text = (Clean $s); src = 'text' } })
      $need = @($pages | Where-Object { ($_.text -replace '\s', '').Length -lt $minChars } | ForEach-Object page)
      if ($need.Count) {
        $ocr = & $pdfPages -Pdf $f.FullName -Pages $need -Width 1800 -Ocr | Out-String | ConvertFrom-Json
        foreach ($o in @($ocr)) {
          $p = $pages | Where-Object page -eq $o.page
          $t = Clean $o.text
          if (($t -replace '\s', '').Length -ge $minChars -and ($t -match '[A-Za-z]{4,}.*[A-Za-z]{4,}')) { $p.text = $t; $p.src = 'ocr' } else { $p.src = 'image' }
        }
      }
    }
    '.pptx' { $pages = @(PptxSlides $f.FullName) }
    '.docx' { $t = (Get-Content -Raw -Encoding UTF8 -LiteralPath (Join-Path $Root ('_text\' + $rel + '.txt')) -ErrorAction SilentlyContinue); $pages = @([pscustomobject]@{ page = 1; text = (Clean $t); src = 'text' }) }
  }
  [IO.File]::WriteAllText($out, (ConvertTo-Json -InputObject @($pages) -Depth 3), $utf8)
  $c = $pages | Group-Object src | ForEach-Object { "$($_.Name)=$($_.Count)" }
  Write-Output ("{0}  [{1}]" -f $rel, ($c -join ' '))
}
