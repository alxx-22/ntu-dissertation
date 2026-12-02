param(
  [Parameter(Mandatory)][string]$Pdf,
  [string]$PngDir,              # if set, render pages to PNG here (p001.png ...)
  [int]$Width = 1400,
  [int[]]$Pages,                # 1-based; default all
  [switch]$Ocr                  # OCR each rendered page with Windows OCR; prints JSON [{page,text}]
)
# Renders PDF pages with the built-in Windows PDF engine (Windows.Data.Pdf) and optionally OCRs them with
# Windows.Media.Ocr - no extra software needed. Used for scanned / handwritten / image-only course files.
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null = [Windows.Storage.StorageFile, Windows.Storage, ContentType = WindowsRuntime]
$null = [Windows.Data.Pdf.PdfDocument, Windows.Data.Pdf, ContentType = WindowsRuntime]
$null = [Windows.Media.Ocr.OcrEngine, Windows.Foundation, ContentType = WindowsRuntime]
$null = [Windows.Graphics.Imaging.BitmapDecoder, Windows.Graphics, ContentType = WindowsRuntime]
$ext = [System.WindowsRuntimeSystemExtensions].GetMethods()
$asTaskOp = $ext | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' } | Select-Object -First 1
$asTaskAct = $ext | Where-Object { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncAction' } | Select-Object -First 1
function Await($op, [Type]$t) { $task = $asTaskOp.MakeGenericMethod($t).Invoke($null, @($op)); [void]$task.Wait(-1); $task.Result }
function AwaitAction($op) { [void]$asTaskAct.Invoke($null, @($op)).Wait(-1) }

$file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync((Resolve-Path -LiteralPath $Pdf).Path)) ([Windows.Storage.StorageFile])
$doc = Await ([Windows.Data.Pdf.PdfDocument]::LoadFromFileAsync($file)) ([Windows.Data.Pdf.PdfDocument])
if (-not $Pages) { $Pages = 1..$doc.PageCount }
$engine = if ($Ocr) { [Windows.Media.Ocr.OcrEngine]::TryCreateFromUserProfileLanguages() }
$results = @()
foreach ($p in $Pages) {
  if ($p -lt 1 -or $p -gt $doc.PageCount) { continue }
  $page = $doc.GetPage($p - 1)
  $opts = New-Object Windows.Data.Pdf.PdfPageRenderOptions
  $opts.DestinationWidth = $Width
  $mem = New-Object Windows.Storage.Streams.InMemoryRandomAccessStream
  AwaitAction ($page.RenderToStreamAsync($mem, $opts))
  if ($PngDir) {
    New-Item -ItemType Directory -Force -Path $PngDir | Out-Null
    $outPath = Join-Path $PngDir ('p{0:D3}.png' -f $p)
    $mem.Seek(0)
    $net = [System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($mem)
    $fs = [IO.File]::Create($outPath); $net.CopyTo($fs); $fs.Close()
  }
  if ($Ocr) {
    $mem.Seek(0)
    $dec = Await ([Windows.Graphics.Imaging.BitmapDecoder]::CreateAsync($mem)) ([Windows.Graphics.Imaging.BitmapDecoder])
    $bmp = Await ($dec.GetSoftwareBitmapAsync()) ([Windows.Graphics.Imaging.SoftwareBitmap])
    $res = Await ($engine.RecognizeAsync($bmp)) ([Windows.Media.Ocr.OcrResult])
    $results += [pscustomobject]@{ page = $p; text = (($res.Lines | ForEach-Object { $_.Text }) -join "`n") }
    $bmp.Dispose()
  }
  $mem.Dispose(); $page.Dispose()
}
if ($Ocr) { $results | ConvertTo-Json -Depth 3 } else { "pages: $($doc.PageCount)" }
