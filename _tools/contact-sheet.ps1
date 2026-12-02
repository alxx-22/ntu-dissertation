param(
  [Parameter(Mandatory)][string]$Pdf,
  [Parameter(Mandatory)][string]$OutDir,
  [int]$Cols = 4, [int]$Rows = 3, [int]$ThumbWidth = 520,
  [string]$Label = ''
)
# Renders a PDF's pages (via pdf-pages.ps1) and tiles them into numbered contact-sheet PNGs
# (Cols x Rows pages each) so many handwritten pages can be skimmed at once.
Add-Type -AssemblyName System.Drawing
$tmp = Join-Path $OutDir ('_pages_' + [IO.Path]::GetFileNameWithoutExtension($Pdf).GetHashCode())
& (Join-Path $PSScriptRoot 'pdf-pages.ps1') -Pdf $Pdf -PngDir $tmp -Width $ThumbWidth | Out-Null
$pngs = @(Get-ChildItem $tmp -Filter 'p*.png' | Sort-Object Name)
$per = $Cols * $Rows; $sheet = 0
for ($i = 0; $i -lt $pngs.Count; $i += $per) {
  $sheet++
  $imgs = @($pngs[$i..([Math]::Min($i + $per, $pngs.Count) - 1)] | ForEach-Object { [Drawing.Image]::FromFile($_.FullName) })
  $cellH = ($imgs | Measure-Object Height -Maximum).Maximum + 26
  $bmp = New-Object Drawing.Bitmap ($Cols * ($ThumbWidth + 8)), ([Math]::Ceiling($imgs.Count / $Cols) * $cellH)
  $g = [Drawing.Graphics]::FromImage($bmp); $g.Clear([Drawing.Color]::White)
  $font = New-Object Drawing.Font 'Arial', 14, ([Drawing.FontStyle]::Bold)
  for ($k = 0; $k -lt $imgs.Count; $k++) {
    $x = ($k % $Cols) * ($ThumbWidth + 8); $y = [Math]::Floor($k / $Cols) * $cellH
    $g.DrawString("$Label p$($i + $k + 1)", $font, [Drawing.Brushes]::Crimson, $x + 4, $y + 2)
    $g.DrawImage($imgs[$k], $x, $y + 24, $imgs[$k].Width, $imgs[$k].Height)
    $g.DrawRectangle([Drawing.Pens]::Gray, $x, $y + 24, $imgs[$k].Width - 1, $imgs[$k].Height - 1)
  }
  $out = Join-Path $OutDir ('{0}-sheet{1}.png' -f ($Label -replace '\W', ''), $sheet)
  $bmp.Save($out, [Drawing.Imaging.ImageFormat]::Png); $g.Dispose(); $bmp.Dispose(); $imgs | ForEach-Object { $_.Dispose() }
  $out
}
Remove-Item $tmp -Recurse -Force
