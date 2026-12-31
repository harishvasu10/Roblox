param([string]$In,[string]$OutDir,[string]$OutName,[double]$From=0,[double]$To=0,[string]$Alg="Default",[int]$Rate=60000000)
# 1080p film -> 2160x3840 H.264 60 Mbps with the graphics chip, through Windows' own encoder. Picture only matters: the sound is put in afterwards.
Add-Type -AssemblyName System.Runtime.WindowsRuntime
$null=[Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]; $null=[Windows.Media.Transcoding.MediaTranscoder,Windows.Media.Transcoding,ContentType=WindowsRuntime]; $null=[Windows.Media.MediaProperties.MediaEncodingProfile,Windows.Media.MediaProperties,ContentType=WindowsRuntime]
$ms=[System.WindowsRuntimeSystemExtensions].GetMethods()
$op=($ms | ? { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncOperation`1' })[0]
$ap=($ms | ? { $_.Name -eq 'AsTask' -and $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.Name -eq 'IAsyncActionWithProgress`1' })[0]
function Wait-Op($o,$t){ $k=$op.MakeGenericMethod($t).Invoke($null,@($o)); $k.Wait(); $k.Result }
$src=Wait-Op ([Windows.Storage.StorageFile]::GetFileFromPathAsync($In)) ([Windows.Storage.StorageFile])
$dir=Wait-Op ([Windows.Storage.StorageFolder]::GetFolderFromPathAsync($OutDir)) ([Windows.Storage.StorageFolder])
$dst=Wait-Op ($dir.CreateFileAsync($OutName,[Windows.Storage.CreationCollisionOption]::ReplaceExisting)) ([Windows.Storage.StorageFile])
$p=[Windows.Media.MediaProperties.MediaEncodingProfile]::CreateMp4([Windows.Media.MediaProperties.VideoEncodingQuality]::Uhd2160p)
$p.Video.Width=2160; $p.Video.Height=3840; $p.Video.Bitrate=$Rate; $p.Video.FrameRate.Numerator=30; $p.Video.FrameRate.Denominator=1; $p.Video.PixelAspectRatio.Numerator=1; $p.Video.PixelAspectRatio.Denominator=1; $p.Video.ProfileId=100
$t=New-Object Windows.Media.Transcoding.MediaTranscoder; $t.HardwareAccelerationEnabled=$true; $t.AlwaysReencode=$true; $t.VideoProcessingAlgorithm=$Alg
if($To -gt 0){ $t.TrimStartTime=[TimeSpan]::FromSeconds($From); $t.TrimStopTime=[TimeSpan]::FromSeconds($To) }
$r=Wait-Op ($t.PrepareFileTranscodeAsync($src,$dst,$p)) ([Windows.Media.Transcoding.PrepareTranscodeResult])
"can: $($r.CanTranscode) $($r.FailureReason)"; if(-not $r.CanTranscode){ exit 1 }
$w=[Diagnostics.Stopwatch]::StartNew(); $k=$ap.MakeGenericMethod([double]).Invoke($null,@($r.TranscodeAsync())); $k.Wait(); "done $([int]$w.Elapsed.TotalSeconds) s, $([math]::Round((Get-Item (Join-Path $OutDir $OutName)).Length/1e6,1)) MB"

