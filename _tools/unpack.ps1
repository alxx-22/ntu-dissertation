param([string]$Zip, [string]$Dest)
# Extracts a zip, trimming trailing spaces/dots from every path segment (Windows can't create those),
# and refusing any entry that would land outside $Dest.
Add-Type -AssemblyName System.IO.Compression, System.IO.Compression.FileSystem
$destFull = [IO.Path]::GetFullPath($Dest)
New-Item -ItemType Directory -Force -Path $destFull | Out-Null
$z = [IO.Compression.ZipFile]::OpenRead($Zip)
$n = 0; $renamed = @{}
try {
  foreach ($e in $z.Entries) {
    if ($e.FullName.EndsWith('/')) { continue }
    $segs = $e.FullName -split '/' | ForEach-Object { $_.Trim().TrimEnd('.').Trim() }
    if ($segs -contains '..' -or $segs -contains '') { Write-Output "skipped unsafe: $($e.FullName)"; continue }
    $rel = $segs -join '\'
    if ($rel -ne ($e.FullName -replace '/', '\')) { $renamed[$e.FullName] = $rel -replace '\\', '/' }
    $out = [IO.Path]::GetFullPath((Join-Path $destFull $rel))
    if (-not $out.StartsWith($destFull + '\')) { Write-Output "skipped outside dest: $($e.FullName)"; continue }
    New-Item -ItemType Directory -Force -Path ([IO.Path]::GetDirectoryName($out)) | Out-Null
    [IO.Compression.ZipFileExtensions]::ExtractToFile($e, $out, $true)
    $n++
  }
} finally { $z.Dispose() }
Write-Output "extracted $n files; $($renamed.Count) paths tidied"
if ($renamed.Count) { $renamed | ConvertTo-Json | Set-Content -Encoding utf8 (Join-Path $destFull '_renamed-paths.json') }
