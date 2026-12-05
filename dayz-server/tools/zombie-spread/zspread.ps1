param([switch]$Apply)
$m='D:\Program Files (x86)\CFTools Software GmbH\Architect\Agent\deployments\Baysic_Sahrani_Plus\mpmissions\dayzOffline.SahraniPlus'; $f="$m\env\zombie_territories.xml"; $ci=[Globalization.CultureInfo]::InvariantCulture
$s='C:\Users\cdb70\AppData\Local\Temp\claude\57dcc18169e3396b\a34f17f2-b8d6-4220-afa1-a026648c78cf\scratchpad\wrp'; Add-Type -Path "$s\Router.cs"; $RT=[Router]::new("$s\roads.csv")
$grid=@{}; for($i=0;$i -lt $RT.N.Count;$i++){ $n=$RT.N[$i]; $k="$([int][math]::Floor($n[0]/100)),$([int][math]::Floor($n[2]/100))"; if(-not $grid[$k]){ $grid[$k]=New-Object System.Collections.Generic.List[int] }; $grid[$k].Add($i) }
function RoadPts($x,$z,$r){ $res=@(); $gx=[int][math]::Floor($x/100); $gz=[int][math]::Floor($z/100); $k=[int][math]::Ceiling($r/100); for($a=-$k;$a -le $k;$a++){ for($c=-$k;$c -le $k;$c++){ $l=$grid["$($gx+$a),$($gz+$c)"]; if($l){ foreach($i in $l){ $n=$RT.N[$i]; $d=[math]::Sqrt([math]::Pow($n[0]-$x,2)+[math]::Pow($n[2]-$z,2)); if($d -le $r*0.9){ $res+=,@($n[0],$n[2]) } } } } }; ,$res }
$raw=[IO.File]::ReadAllText($f); $nl="`r`n"; $rep=0; $added=0; $sumBefore=0; $sumAfter=0; $log=@()
$rx='(?m)^([ \t]*)<zone name="(InfectedCity|InfectedVillage)" smin="(\d+)" smax="(\d+)" dmin="(\d+)" dmax="(\d+)" x="([-\d.]+)" z="([-\d.]+)" r="([\d.]+)"/>(?=\r?$)'
$sb=New-Object Text.StringBuilder; $pos=0; foreach($mm in [regex]::Matches($raw,$rx)){ [void]$sb.Append($raw.Substring($pos,$mm.Index-$pos)); $pos=$mm.Index+$mm.Length; $outTxt=& {
  $ind=$mm.Groups[1].Value; $nm=$mm.Groups[2].Value; $smin=$mm.Groups[3].Value; $smax=$mm.Groups[4].Value; $dmin=[int]$mm.Groups[5].Value; $dmax=[int]$mm.Groups[6].Value; $x=[double]::Parse($mm.Groups[7].Value,$ci); $z=[double]::Parse($mm.Groups[8].Value,$ci); $r=[double]::Parse($mm.Groups[9].Value,$ci)
  if($r -lt 100){ return $mm.Value.TrimEnd("`r") }
  $N= if($r -ge 220){5} elseif($r -ge 150){4} else {3}
  $cand=RoadPts $x $z $r; $pick=@(,@($x,$z))
  # farthest-point picks among road points, min spacing 50 m
  while($pick.Count -lt $N -and $cand.Count -gt 0){ $best=$null; $bd=-1; foreach($p in $cand){ $md=1e9; foreach($q in $pick){ $d=[math]::Sqrt([math]::Pow($p[0]-$q[0],2)+[math]::Pow($p[1]-$q[1],2)); if($d -lt $md){$md=$d} }; if($md -gt $bd){ $bd=$md; $best=$p } }; if($bd -lt 50){ break }; $pick+=,$best }
  # fill with ring points if roads ran out
  $ang=0; while($pick.Count -lt $N){ $pick+=,@(($x+[math]::Cos($ang)*$r*0.6),($z+[math]::Sin($ang)*$r*0.6)); $ang+=2*[math]::PI/($N-1) }
  $k=$pick.Count; $sr=[int][math]::Max(50,[math]::Round($r/[math]::Sqrt($k)/5)*5)
  $dn=[int][math]::Max(1,[math]::Round($dmin/$k)); $dx=[int][math]::Max($dn+1,[math]::Round($dmax/$k))
  $script:rep++; $script:added+=$k-1; $script:sumBefore+=$dmax; $script:sumAfter+=$dx*$k
  $lines=$pick | %{ "$ind<zone name=`"$nm`" smin=`"$smin`" smax=`"$smax`" dmin=`"$dn`" dmax=`"$dx`" x=`"$([math]::Round($_[0],2).ToString($ci))`" z=`"$([math]::Round($_[1],2).ToString($ci))`" r=`"$sr`"/>" }
  ($lines -join $nl) }; [void]$sb.Append($outTxt); if($raw[$pos-1] -eq "`r"){ } }; [void]$sb.Append($raw.Substring($pos)); $new=$sb.ToString()
[xml]$px=$new
"zones split: $rep -> +$added zones; total dmax before $sumBefore after $sumAfter"
$px.'territory-type'.territory | %{ $z=@($_.zone); if($z[0].name -in 'InfectedCity','InfectedVillage'){ "$($z[0].name): $($z.Count) zones" } }
if($Apply){ $h=(Get-FileHash $f).Hash.Substring(0,8); Copy-Item $f "$f.bak-20261202-zspread"; [IO.File]::WriteAllText($f,$new,[Text.UTF8Encoding]::new($false)); "written: $h -> $((Get-FileHash $f).Hash)" }



