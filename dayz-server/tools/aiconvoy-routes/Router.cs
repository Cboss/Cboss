using System; using System.Collections.Generic; using System.IO; using System.Globalization; using System.Linq;
public class Router {
  public List<double[]> N = new List<double[]>();          // x,y,z
  public List<List<Tuple<int,double>>> A = new List<List<Tuple<int,double>>>();
  public static double GapTol=14; public int[] Comp; public int GapEdges; public int Parts;
  Dictionary<long,List<int>> grid = new Dictionary<long,List<int>>();
  static long Key(int gx,int gz){ return ((long)gx<<32) ^ (uint)gz; }
  int Find(double x,double z,double tol){ int gx=(int)Math.Floor(x/4), gz=(int)Math.Floor(z/4); int best=-1; double bd=tol;
    for(int a=-1;a<=1;a++) for(int c=-1;c<=1;c++){ List<int> l; if(grid.TryGetValue(Key(gx+a,gz+c),out l)) foreach(int i in l){ double d=Math.Sqrt((N[i][0]-x)*(N[i][0]-x)+(N[i][2]-z)*(N[i][2]-z)); if(d<bd){bd=d;best=i;} } } return best; }
  int Node(double x,double y,double z){ int f=Find(x,z,1.0); if(f>=0) return f; N.Add(new double[]{x,y,z}); A.Add(new List<Tuple<int,double>>()); int gx=(int)Math.Floor(x/4), gz=(int)Math.Floor(z/4); long k=Key(gx,gz); if(!grid.ContainsKey(k)) grid[k]=new List<int>(); grid[k].Add(N.Count-1); return N.Count-1; }
  void Edge(int a,int b,double w){ if(a==b) return; A[a].Add(Tuple.Create(b,w)); A[b].Add(Tuple.Create(a,w)); }
  static double Fac(string m){ m=m.ToLowerInvariant(); if(m.Contains("decal")||m.Contains("runway")) return -1; if(m.Contains("\\mud\\")||m.Contains("\\path\\")||m.Contains("pathenoch")) return 4; if(m.Contains("gravel")||m.Contains("grav_")) return 1.4; return 1.0; }
  public Router(string csv){ var ci=CultureInfo.InvariantCulture; var owner=new Dictionary<int,HashSet<int>>();
    foreach(var line in File.ReadAllLines(csv)){ var f=line.Split(';'); if(f.Length<5||f[4]=="") continue; double fac=Fac(f[0]); if(fac<0) continue; Parts++;
      var pts=f[4].Split('|').Select(s=>s.Split(' ').Select(v=>double.Parse(v,ci)).ToArray()).ToList(); int prev=-1; double[] pp=null; int pid=Parts;
      foreach(var p in pts){ int id=Node(p[0],p[1],p[2]); if(!owner.ContainsKey(id)) owner[id]=new HashSet<int>(); owner[id].Add(pid); if(prev>=0){ double d=Math.Sqrt(Math.Pow(p[0]-pp[0],2)+Math.Pow(p[2]-pp[2],2)); Edge(prev,id,d*fac);} prev=id; pp=p; } }
    // gap edges for dead ends (crossroads objects are not in the road net)
    int n=N.Count; for(int i=0;i<n;i++){ if(A[i].Count!=1) continue; double x=N[i][0], z=N[i][2]; int gx=(int)Math.Floor(x/4), gz=(int)Math.Floor(z/4);
      for(int a=-7;a<=7;a++) for(int c=-7;c<=7;c++){ List<int> l; if(!grid.TryGetValue(Key(gx+a,gz+c),out l)) continue; foreach(int j in l){ if(j==i) continue; if(owner[j].Overlaps(owner[i])) continue; double d=Math.Sqrt(Math.Pow(N[j][0]-x,2)+Math.Pow(N[j][2]-z,2)); if(d<=GapTol && d>0){ bool exists=A[i].Any(t=>t.Item1==j); if(!exists){ Edge(i,j,d*2.0); GapEdges++; } } } } }
    Comp=new int[N.Count]; for(int i=0;i<Comp.Length;i++) Comp[i]=-1; int cid=0; for(int i=0;i<N.Count;i++){ if(Comp[i]>=0) continue; var st=new Stack<int>(); st.Push(i); Comp[i]=cid; while(st.Count>0){ int u=st.Pop(); foreach(var t in A[u]) if(Comp[t.Item1]<0){ Comp[t.Item1]=cid; st.Push(t.Item1);} } cid++; } }
  public int Nearest(double x,double z,int comp){ int best=-1; double bd=1e18; for(int i=0;i<N.Count;i++){ if(comp>=0&&Comp[i]!=comp) continue; double d=Math.Pow(N[i][0]-x,2)+Math.Pow(N[i][2]-z,2); if(d<bd){bd=d;best=i;} } return best; }
  public double NearestDist(double x,double z){ int i=Nearest(x,z,-1); return Math.Sqrt(Math.Pow(N[i][0]-x,2)+Math.Pow(N[i][2]-z,2)); }
  public int BigComp(){ var c=new Dictionary<int,int>(); foreach(int v in Comp){ if(!c.ContainsKey(v)) c[v]=0; c[v]++; } return c.OrderByDescending(k=>k.Value).First().Key; }
  public string CompSizes(){ var c=new Dictionary<int,int>(); foreach(int v in Comp){ if(!c.ContainsKey(v)) c[v]=0; c[v]++; } return string.Join(",", c.Values.OrderByDescending(v=>v).Take(8)); }
  public List<int> Path(int s,int t){ var dist=new double[N.Count]; var prev=new int[N.Count]; for(int i=0;i<N.Count;i++){dist[i]=1e18;prev[i]=-1;} dist[s]=0; var pq=new SortedSet<Tuple<double,int>>(); pq.Add(Tuple.Create(0.0,s));
    while(pq.Count>0){ var m=pq.Min; pq.Remove(m); int u=m.Item2; if(u==t) break; if(m.Item1>dist[u]) continue; foreach(var e in A[u]){ double nd=dist[u]+e.Item2; if(nd<dist[e.Item1]){ if(dist[e.Item1]<1e17) pq.Remove(Tuple.Create(dist[e.Item1],e.Item1)); dist[e.Item1]=nd; prev[e.Item1]=u; pq.Add(Tuple.Create(nd,e.Item1)); } } }
    var path=new List<int>(); if(prev[t]<0&&s!=t) return path; for(int v=t;v>=0;v=prev[v]) path.Add(v); path.Reverse(); return path; }
  public List<double[]> Resample(List<int> path,double step){ var o=new List<double[]>(); if(path.Count==0) return o; var P=path.Select(i=>N[i]).ToList(); o.Add(P[0]); double carry=0;
    for(int i=1;i<P.Count;i++){ double[] a=P[i-1], b=P[i]; double L=Math.Sqrt(Math.Pow(b[0]-a[0],2)+Math.Pow(b[2]-a[2],2)); double pos=step-carry; while(pos<=L){ double t=pos/L; o.Add(new double[]{a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t}); pos+=step; } carry=L-(pos-step); }
    var last=P[P.Count-1]; var lo=o[o.Count-1]; if(Math.Sqrt(Math.Pow(last[0]-lo[0],2)+Math.Pow(last[2]-lo[2],2))>3) o.Add(last); return o; }
  public static double Len(List<double[]> w){ double d=0; for(int i=1;i<w.Count;i++) d+=Math.Sqrt(Math.Pow(w[i][0]-w[i-1][0],2)+Math.Pow(w[i][2]-w[i-1][2],2)); return d; }
  public double MaxGapOnPath(List<int> path){ double m=0; for(int i=1;i<path.Count;i++){ var a=N[path[i-1]]; var b=N[path[i]]; double d=Math.Sqrt(Math.Pow(b[0]-a[0],2)+Math.Pow(b[2]-a[2],2)); if(d>m) m=d; } return m; }
}

