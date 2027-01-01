# Guard in its own process, checks every 0.5 s. Ends ONLY the target (by name, or by one pid for the self test).
# The minutes allowed are read from the deadline file, so they can be extended while it runs.
param([string]$Name = 'RobloxStudioBeta', [int]$OnlyPid = 0, [double]$MinCommit = 0.6, [double]$MinFree = 0.10, [double]$FreeSec = 5, [double]$MaxLag = 3, [string]$Log = 'curve.csv', [string]$DeadlineFile = 'deadline.txt')
$D = 'C:\Users\HP\Downloads\roblox_studio_short16\tools'
Add-Type @'
using System;using System.Diagnostics;using System.IO;using System.Threading;using System.Runtime.InteropServices;
public class Guard2{
[StructLayout(LayoutKind.Sequential)]public struct PI{public int cb;public UIntPtr CommitTotal,CommitLimit,CommitPeak,PhysTotal,PhysAvail,Cache,KTotal,KPaged,KNon,Page;public int H,P,T;}
[DllImport("psapi.dll")]static extern bool GetPerformanceInfo(out PI p,int cb);
static Process[] Targets(string n,int pid){ if(pid>0){try{return new[]{Process.GetProcessById(pid)};}catch{return new Process[0];}} return Process.GetProcessesByName(n);}
public static string Run(string dir,string name,int pid,double minC,double minF,double fSec,double lag,string log,string dl){
 double G=1024.0*1024*1024; var t=Stopwatch.StartNew(); double last=0,lowSince=-1,lastLog=-9,minCs=99,minFs=99,maxLag=0;
 string lf=Path.Combine(dir,log), df=Path.Combine(dir,dl); double mins=5; double lastDl=-9;
 while(true){
  double now=t.Elapsed.TotalSeconds, gap=now-last; last=now; if(gap>maxLag)maxLag=gap;
  PI p; GetPerformanceInfo(out p,Marshal.SizeOf(typeof(PI))); double pg=(double)p.Page.ToUInt64();
  double c=(p.CommitLimit.ToUInt64()-(double)p.CommitTotal.ToUInt64())*pg/G, f=p.PhysAvail.ToUInt64()*pg/G;
  if(c<minCs)minCs=c; if(f<minFs)minFs=f;
  if(f<minF){if(lowSince<0)lowSince=now;}else lowSince=-1;
  if(now-lastDl>5){lastDl=now;try{mins=double.Parse(File.ReadAllText(df).Trim(),System.Globalization.CultureInfo.InvariantCulture);}catch{}}
  string why=null;
  if(c<minC)why="commit headroom "+c.ToString("F2")+" GB";
  else if(lowSince>=0&&now-lowSince>=fSec)why="free memory "+f.ToString("F2")+" GB for "+fSec+" s";
  else if(gap>lag)why="heavy paging, loop took "+gap.ToString("F1")+" s";
  else if(now>mins*60)why="time limit "+mins+" min";
  if(why!=null||now-lastLog>=2.4){ lastLog=now; double ws=0,pm=0; foreach(var x in Targets(name,pid)){try{ws+=x.WorkingSet64/G;pm+=x.PrivateMemorySize64/G;}catch{}}
   try{File.AppendAllText(lf,DateTime.Now.ToString("HH:mm:ss")+","+f.ToString("F2")+","+c.ToString("F2")+","+ws.ToString("F2")+","+pm.ToString("F2")+","+gap.ToString("F1")+(why!=null?","+why:"")+"\r\n");}catch{} }
  if(why!=null){ int k=0; foreach(var x in Targets(name,pid)){try{x.Kill();k++;}catch{}} return "GUARD: "+why+"; ended "+k+" process(es); lowest free "+minFs.ToString("F2")+", lowest commit headroom "+minCs.ToString("F2")+", longest loop "+maxLag.ToString("F1")+" s, ran "+now.ToString("F0")+" s"; }
  if(File.Exists(Path.Combine(dir,"stop_guard.txt")))return "stopped on request; lowest free "+minFs.ToString("F2")+", lowest commit headroom "+minCs.ToString("F2")+", longest loop "+maxLag.ToString("F1")+" s";
  Thread.Sleep(500);
 }}}
'@
try { (Get-Process -Id $PID).PriorityClass = 'High' } catch {}
$r = [Guard2]::Run($D, $Name, $OnlyPid, $MinCommit, $MinFree, $FreeSec, $MaxLag, $Log, $DeadlineFile)
Add-Content "$D\guard_result.txt" ("{0:HH:mm:ss} {1}" -f (Get-Date), $r)
$r

