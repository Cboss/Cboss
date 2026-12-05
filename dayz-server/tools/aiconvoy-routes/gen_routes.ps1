# Sahrani AI Convoy route generator (2026-12-01).
# 1) extracts SahraniPlus.wrp from sara_world.pbo, 2) dumps the WRP road net to roads.csv,
# 3) routes town-to-town over the road graph (Router.cs) and writes Route01..RouteNN.json.
param(
  [string]$Deploy = 'D:\Program Files (x86)\CFTools Software GmbH\Architect\Agent\deployments\Baysic_Sahrani_Plus',
  [string]$Work   = "$PSScriptRoot",
  [string]$Template = "$Deploy\profiles\AIConvoy\_backup-20261201-routes\Recorded_2026-12-01_00-33-56.json",
  [double]$Step = 15
)
$ci = [Globalization.CultureInfo]::InvariantCulture

# --- 1) extract the .wrp from the PBO (header: name\0 + 5 uint32, first entry may carry a product block)
$pbo = "$Deploy\@2978904456\Addons\sara_world.pbo"
if (-not (Test-Path "$Work\SahraniPlus.wrp")) {
  $fs = [IO.File]::OpenRead($pbo); $br = New-Object IO.BinaryReader($fs); $ents = @(); $first = $true
  while ($true) {
    $sb = New-Object Text.StringBuilder; while (($c = $br.ReadByte()) -ne 0) { [void]$sb.Append([char]$c) }
    $n = $sb.ToString(); $v = 0..4 | % { $br.ReadUInt32() }
    if ($first -and $n -eq '') { $first = $false; while ($true) { $k = New-Object Text.StringBuilder; while (($c = $br.ReadByte()) -ne 0) { [void]$k.Append([char]$c) }; if ($k.Length -eq 0) { break }; while ($br.ReadByte() -ne 0) {} }; continue }
    $first = $false; if ($n -eq '') { break }; $ents += [pscustomobject]@{ N = $n; S = $v[4] }
  }
  $off = $fs.Position; foreach ($e in $ents) { if ($e.N -like '*.wrp') { $wo = $off; $wl = $e.S; break }; $off += $e.S }
  $fs.Position = $wo; $buf = $br.ReadBytes($wl); $fs.Close(); [IO.File]::WriteAllBytes("$Work\SahraniPlus.wrp", $buf)
}

# --- 2) dump road parts (model; x;y;z; points "x y z|x y z")
$dump = @'
using System; using System.Text; using System.IO; using System.Globalization;
public static class WrpDump {
  public static int Dump(string path, int lo, int hi, string outCsv){
    byte[] b = File.ReadAllBytes(path); var enc = Encoding.GetEncoding(28591); var sw=new StreamWriter(outCsv); int n=0; var ci=CultureInfo.InvariantCulture;
    for(int i=lo;i<hi-5;i++){ if(b[i]=='.'&&b[i+1]=='p'&&b[i+2]=='3'&&b[i+3]=='d'&&b[i+4]==0){
      int st=i; while(st>0 && b[st-1]>=32 && b[st-1]<127) st--; string name=enc.GetString(b,st,i+4-st); int p=i+5; i+=4;
      float[] t=new float[12]; for(int k=0;k<12;k++) t[k]=BitConverter.ToSingle(b,p+4*k);
      bool ok=true; for(int k=0;k<9;k++) if(!(Math.Abs(t[k])<=1.01f)) ok=false; if(!(t[9]>-100&&t[9]<21000&&t[11]>-100&&t[11]<21000)) ok=false; if(!ok) continue;
      string pts="";
      for(int cnt=2;cnt<=64 && pts=="";cnt++){ int ps=st-(cnt+8)-12*cnt; int cpos=ps-2; if(cpos<0) break; if(BitConverter.ToUInt16(b,cpos)!=cnt) continue;
        var sb=new StringBuilder(); bool ok2=true; for(int k=0;k<cnt;k++){ double x=BitConverter.ToSingle(b,ps+12*k), y=BitConverter.ToSingle(b,ps+4+12*k), z=BitConverter.ToSingle(b,ps+8+12*k); if(!(x>-100&&x<21000&&z>-100&&z<21000&&y>-50&&y<1500)) ok2=false; else if(Math.Sqrt((x-t[9])*(x-t[9])+(z-t[11])*(z-t[11]))>80) ok2=false; sb.Append(string.Format(ci,"{0:F2} {1:F2} {2:F2}|",x,y,z)); } if(ok2) pts=sb.ToString().TrimEnd('|'); }
      sw.WriteLine(string.Format(ci,"{0};{1:F2};{2:F2};{3:F2};{4}",name,t[9],t[10],t[11],pts)); n++; } }
    sw.Close(); return n; } }
'@
Add-Type -TypeDefinition $dump -Language CSharp
if (-not (Test-Path "$Work\roads.csv")) { [WrpDump]::Dump("$Work\SahraniPlus.wrp", 13000000, 17700000, "$Work\roads.csv") | Out-Null }

# --- 3) route + write JSON (format matches the mod's recorder output: 4-space indent, LF)
Add-Type -Path "$Work\Router.cs"
$R = [Router]::new("$Work\roads.csv"); $bc = $R.BigComp()
$rec = Get-Content $Template -Raw | ConvertFrom-Json
$L = @{ Cayo=@(9461,6223); Paraiso=@(11180,8725); Ortego=@(12189,6726); Obregan=@(14403,10760); Tlaloc=@(10758,12730); Mercalillo=@(13369,11193); Bagango=@(14790,13314); Everon=@(16683,9410); Masbete=@(17038,14239); 'Pita Airfield'=@(19172,13969); Carmen=@(12279,13203); Mataredo=@(10753,16391); 'Camp Baros'=@(13608,15167); Gulan=@(8704,7834); Dolores=@(11258,6088); Hunapu=@(7732,15915); Corazol=@(13595,9118) }
$pairs = @(@('Cayo','Paraiso'),@('Ortego','Obregan'),@('Dolores','Gulan'),@('Corazol','Everon'),@('Mercalillo','Bagango'),@('Bagango','Pita Airfield'),@('Tlaloc','Carmen'),@('Carmen','Mataredo'),@('Mataredo','Hunapu'),@('Camp Baros','Masbete'))
$out = "$Work\routes_out"; New-Item -ItemType Directory -Force $out | Out-Null; $n = 0
foreach ($pr in $pairs) {
  $n++; $a = $L[$pr[0]]; $c = $L[$pr[1]]
  $path = $R.Path($R.Nearest($a[0],$a[1],$bc), $R.Nearest($c[0],$c[1],$bc)); $w = $R.Resample($path, $Step)
  $name = "Route $n - $($pr[0]) to $($pr[1])"
  $vs = ($rec.VehicleSlots | % { "        `"$_`"" }) -join ",`n"; $cs = ($rec.CrewSlots | % { "        `"$_`"" }) -join ",`n"
  $wp = ($w | % { "        [`n            " + $_[0].ToString('0.###',$ci) + ",`n            " + $_[1].ToString('0.###',$ci) + ",`n            " + $_[2].ToString('0.###',$ci) + "`n        ]" }) -join ",`n"
  $txt = "{`n    `"Name`": `"$name`",`n    `"Enabled`": $($rec.Enabled),`n    `"SpeedKmh`": $(([double]$rec.SpeedKmh).ToString('0.0',$ci)),`n    `"VehicleCount`": $($rec.VehicleCount),`n    `"AmbushWaypointIndex`": $($rec.AmbushWaypointIndex),`n    `"VehiclePin`": `"$($rec.VehiclePin)`",`n    `"Crew`": `"$($rec.Crew)`",`n    `"VehicleSlots`": [`n$vs`n    ],`n    `"CrewSlots`": [`n$cs`n    ],`n    `"VehiclePool`": [],`n    `"CrewPool`": [],`n    `"StartLocationName`": `"$($pr[0])`",`n    `"EndLocationName`": `"$($pr[1])`",`n    `"Waypoints`": [`n$wp`n    ]`n}"
  $fn = 'Route{0:D2}' -f $n; [IO.File]::WriteAllText("$out\$fn.json", $txt, [Text.UTF8Encoding]::new($false)); $null = $txt | ConvertFrom-Json
  "{0}: {1} - {2:N1} km, {3} waypoints" -f $fn, $name, ([Router]::Len($w)/1000), $w.Count
}
