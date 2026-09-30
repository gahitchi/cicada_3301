# Native reference programs: 2000-rune plaintext p_i = (i*7 + i//3) % 29, Vigenere c = p + k, q = 0.8,
# CM1 = coin drawn only on a collision (short-circuit), CM3 = coin drawn at every loop test. Prints ciphertext values.
S=$1
php -r '$s=(int)$argv[1]; foreach([1,3] as $cm){ mt_srand($s); $prev=-1; $o=[]; for($i=0;$i<2000;$i++){ $p=($i*7+intdiv($i,3))%29; $k=mt_rand(0,28); $c=($p+$k)%29;
  while(true){ if($cm==3){ $u=mt_rand()/mt_getrandmax(); $r=($u<0.8)&&($c==$prev);} else { if($c!=$prev){$r=false;} else {$u=mt_rand()/mt_getrandmax(); $r=$u<0.8;} } if(!$r) break; $k=mt_rand(0,28); $c=($p+$k)%29; }
  $o[]=$c; $prev=$c;} echo "php7 map3 cm$cm ".implode(",",$o)."\n"; }' $S
ruby -e 's=ARGV[0].to_i; [1,3].each{|cm| r=Random.new(s); prev=-1; o=[]; 2000.times{|i| p=(i*7+i/3)%29; k=r.rand(29); c=(p+k)%29
  loop{ if cm==3 then u=r.rand; rd=(u<0.8)&&(c==prev) else if c!=prev then rd=false else u=r.rand; rd=u<0.8 end end; break unless rd; k=r.rand(29); c=(p+k)%29 }
  o<<c; prev=c}; puts "ruby map6 cm#{cm} "+o.join(",")}' $S
perl -e '$s=$ARGV[0]; for $cm (1,3){ srand($s); $prev=-1; @o=(); for $i (0..1999){ $p=($i*7+int($i/3))%29; $k=int(rand(29)); $c=($p+$k)%29;
  while(1){ if($cm==3){ $u=rand(); $r=($u<0.8)&&($c==$prev);} else { if($c!=$prev){$r=0;} else {$u=rand(); $r=$u<0.8;} } last unless $r; $k=int(rand(29)); $c=($p+$k)%29; }
  push @o,$c; $prev=$c;} print "perl map9 cm$cm ".join(",",@o)."\n"; }' $S
cat > /tmp/claude-0/J.java <<'JEOF'
import java.util.Random;
public class J { public static void main(String[] a){ long s=Long.parseLong(a[0]); for(int cm: new int[]{1,3}){ for(int mp=7;mp<=8;mp++){ Random r=new Random(s); int prev=-1; StringBuilder sb=new StringBuilder();
 for(int i=0;i<2000;i++){ int p=(i*7+i/3)%29; int k= mp==7? r.nextInt(29) : (int)(r.nextDouble()*29); int c=(p+k)%29;
  while(true){ boolean rd; if(cm==3){ double u=r.nextDouble(); rd=(u<0.8)&&(c==prev);} else { if(c!=prev) rd=false; else { double u=r.nextDouble(); rd=u<0.8; } } if(!rd) break; k= mp==7? r.nextInt(29) : (int)(r.nextDouble()*29); c=(p+k)%29; }
  sb.append(c); if(i<1999) sb.append(","); prev=c; }
 System.out.println("java map"+mp+" cm"+cm+" "+sb); } } } }
JEOF
(cd /tmp/claude-0 && javac J.java 2>/dev/null && java -cp /tmp/claude-0 J $S 2>/dev/null)
python3 -c '
import random,sys
s=sys.argv[1]; s=int(s) if s.lstrip("-").isdigit() else s
for mp in (0,1,2):
 for cm in (1,2,3):
  r=random.Random(s); prev=-1; o=[]
  K=[lambda:r.randrange(29), lambda:int(r.random()*29), lambda:r.getrandbits(32)%29][mp]
  C=(lambda:r.getrandbits(32)/4294967296.0) if cm==2 else r.random
  for i in range(2000):
   p=(i*7+i//3)%29; k=K(); c=(p+k)%29
   while True:
    if cm==3: u=C(); rd=(u<0.8) and c==prev
    elif c!=prev: rd=False
    else: u=C(); rd=u<0.8
    if not rd: break
    k=K(); c=(p+k)%29
   o.append(c); prev=c
  print("py3 map%d cm%d "%(mp,cm)+",".join(map(str,o)))
' "$S"
