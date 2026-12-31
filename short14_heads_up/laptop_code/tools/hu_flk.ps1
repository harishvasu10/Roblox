# .\hu_flk.ps1 folder "a,b,cut;cut|a,b,cut;cut" : flicker checks of several parts, two at a time (last picture not included)
param([string]$fo,[string]$parts)
$R='SHORT14_FOLDER'; $bp=(Get-ChildItem 'C:\Program Files\Blender Foundation\Blender 5.3\*\python\bin\python.exe' | Select-Object -First 1).FullName; $env:PYTHONPATH="$R\tools\pylib"
$q=$parts.Split('|'); for($i=0;$i -lt $q.Count;$i+=2){ $j=@(); foreach($p in $q[$i..([Math]::Min($i+1,$q.Count-1))]){ $v=$p.Split(','); $c=$v[2].Replace(';',','); if(-not $c){$c='0'}; $env:TAG="_$($v[0])"; $j+=Start-Process $bp -ArgumentList 'hu_measure.py','flicker',"film/$fo",$v[0],$v[1],$c -WorkingDirectory "$R\tools" -RedirectStandardOutput "$R\look\flk_$($v[0]).txt" -WindowStyle Hidden -PassThru }; $j | Wait-Process -Timeout 200 }
foreach($p in $q){ $a=$p.Split(',')[0]; "== $a"; Get-Content "$R\look\flk_$a.txt" | Select-Object -First 2 }
Remove-Item Env:PYTHONPATH,Env:TAG
