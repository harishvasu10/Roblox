# .\hu_refilm.ps1 name 'a-b,a-b' [aside folder] : moves the old pictures aside (nothing is deleted) and films them again in the background
param([string]$name, [string]$list, [string]$aside = 'rBold4')
$root = 'SHORT14_FOLDER'
$n = 0; $o = "$root\film\$aside"; while (Test-Path "$o") { $n++; $o = "$root\film\$aside`_$n" }
New-Item -ItemType Directory $o | Out-Null
$c = 0; foreach ($p in $list.Split(',')) { $q = $p.Split('-'); foreach ($f in [int]$q[0]..[int]$q[1]) { $x = "$root\film\rB\{0:d5}.jpg" -f $f; if (Test-Path $x) { Move-Item $x $o; $c++ } } }
$env:PAR = '1'; Remove-Item Env:STILL -ErrorAction SilentlyContinue; $env:LIST = $list
$pr = Start-Process C:\Python313\python.exe -ArgumentList '-u', 'hu_recp.py', '0', '0', 'rB', '1920', '.2', '18' -WorkingDirectory "$root\tools" -RedirectStandardOutput "$root\look\rec_$name.txt" -RedirectStandardError "$root\look\rec_${name}_e.txt" -WindowStyle Hidden -PassThru
"moved aside $c to $o, recorder id $($pr.Id)"
