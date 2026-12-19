const ctx=document.querySelector('#can').getContext('2d',{alpha:false,willReadFrequently:true}),C=ctx,P=Math.PI,B='#080f20',W='#fff9ee',Y='#ffbd4c',A='#ffdb91',D='#2354c7'
const names='The coffee|Inside Visa|The Fresno Drop|The shared network|Behind the tap|Follow the money|The $40B machine|The acceptance problem|Competing networks|Lessons|The next payment'.toUpperCase().split('|')
let t=0,u=0,e=0,R,K,N,S,F
const cap=x=>Math.min(1,Math.max(0,x)),ease=x=>1-(1-cap(x))**4
function txt(s,x,y,sz,col=W,width=1680,al='left',style='800'){
 C.save();C.fillStyle=col;C.textAlign=al;C.textBaseline='middle';C.font=style+' '+sz+'px '+(style=='italic'?'Georgia,serif':style=='500'?'monospace':'"Open Sans",sans-serif')
 if(C.measureText(s).width>width)C.font=C.font.replace(sz+'px',Math.floor(sz*width/C.measureText(s).width)+'px')
 C.fillText(s,x,y,width);C.restore()
}
function line(points,col,w=3){C.beginPath();points.forEach(([x,y],j)=>j?C.lineTo(x,y):C.moveTo(x,y));C.strokeStyle=col;C.lineWidth=w;C.stroke()}
function box(x,y,w,h,c,r=0){C.fillStyle=c;C.beginPath();C.roundRect(x,y,w,h,r);C.fill()}
function dot(x,y,r,c){C.beginPath();C.arc(x,y,r,0,2*P);C.fillStyle=c;C.fill()}
function ring(x,y,r,c,w,a=1,offset=-P/2){C.beginPath();C.arc(x,y,r,offset,offset+a*P*2);C.lineWidth=w;C.strokeStyle=c;C.stroke()}
function alpha(q,fn){C.save();C.globalAlpha*=cap(q);fn();C.restore()}
let bg=document.createElement('canvas');bg.width=1920;bg.height=1080
let bc=bg.getContext('2d'),g=bc.createRadialGradient(1390,498,30,1390,498,1390)
g.addColorStop(0,'#123775');g.addColorStop(.58,'#091830');g.addColorStop(1,'#030915');bc.fillStyle=g;bc.fillRect(0,0,1920,1080)
for(let i=0;i<5000;i++){bc.fillStyle='rgba(125,182,250,.07)';bc.fillRect(Math.random()*1920,Math.random()*1080,2,2)}
function header(light=false){
 let col=light?B:W
 box(80,71,35,10,light?D:Y);box(89,86,21,9,light?B:A)
 txt('HOW IT WORKS',130,82,28,col);txt(('0'+R.c).slice(-2)+'   /   '+names[R.c-1],1810,83,25,col,920,'right','500')
 line([[81,130],[1820,130]],light?'#233b5833':'#afcefb33',1)
}
function title(h=R.h,s=R.sub,x=118,y=485,w=786){
 let parts=h.split('/');if(parts.length==1&&h.length>13&&h.includes(' ')){let m=h.split(' '),i=Math.ceil(m.length/2);parts=[m.slice(0,i).join(' '),m.slice(i).join(' ')]}
 parts.forEach((v,i)=>{let a=ease(t*1.6-i*.18);alpha(a,()=>txt(v,x+28*u-(1-a)*65,y+133*(i-(parts.length-1)/2),143,i?A:W,w,'left',i?'italic':'800'))})
 alpha(ease(t*1.65-.38),()=>txt(s,x+25*u,y+177+63*(parts.length-1),47,Y,w,'left','600'))
}
const center=(h,sub)=>{txt(h,960,250+(1-e)*60,86,W,1620,'center');txt(sub,960,902,45,Y,1550,'center','600')}
function kinetic(){
 let s=R.h.split('/');for(let j=0;j<16;j++){ring(1590,550,245+j*46,'#3b77d23d',2,.53,t*.08+j*.17)}
 s.forEach((l,j)=>{let a=ease(1.5*t-j*.28);alpha(a,()=>txt(l,960,520+170*(j-(s.length-1)/2)+110*(1-a),Math.round((K=='Kvisa'?307:185)*(1+.055*u)),j?A:W,1670,'center',K=='Kvisa'?'italic 900':j?'italic':'800'))})
 box(960-160*e,735,320*e,6,Y,3);alpha(ease(t-.28),()=>txt(R.sub,960,818,49,Y,1610,'center','600'))
}
function flow(){
 let arr=({4:['You','Café','Acquirer','Issuer'],47:['Bank A','Visa','Bank B'],126:['Shop','UPI','RuPay','Issuer'],57:['Issuer','Settlement','Acquirer'],151:['Merchant','Acquirer','Visa','Issuer']})[N]||['Merchant','Acquirer','Visa','Issuer']
 center(R.h,R.sub)
 let pts=arr.map((s,j)=>[264+1392*j/(arr.length-1),554+36*Math.sin(u*3+j)])
 for(let j=1;j<arr.length;j++){
  let a=pts[j-1],b=pts[j],v=(t*.9+j*.24)%1
  if(K=='Hresponse')v=1-v
  line([a,b],A,3);dot(a[0]+v*(b[0]-a[0]),a[1]+v*(b[1]-a[1]),13,Y)
 }
 arr.forEach((s,j)=>{let [x,y]=pts[j],z=ease(t*1.9-j*.26);alpha(z,()=>{dot(x,y,128*z,s=='Visa'?D:'#08162e');ring(x,y,127*z,j%2?A:Y,4,z);txt(s,x,y,44,W,210,'center')})})
}
function clock(){
 let x=1390,y=548;title()
 for(let j=0;j<90;j++){let a=j*P/45-t*.15;let z=j%5?326:307;line([[x+z*Math.sin(a),y+z*Math.cos(a)],[x+341*Math.sin(a),y+341*Math.cos(a)]],j%5?'#5278b8':W,3)}
 ring(x,y,290,Y,11,.78*e,t*.68)
 let val=N==10?'$'+Math.round(55*e)+'M':Math.round(8166*e).toLocaleString('en-US')
 txt(val,x,y,124,W,483,'center')
}
function stack(){
 title();for(let j=0;j<9;j++){let a=ease(1.35*t-.145*j),x=1320+j*11+450*(1-a),y=744-j*52
 alpha(a,()=>{C.save();C.translate(x,y);C.rotate(-.11+.14*u);box(-260,-130,520,266,'#0b2045',16);box(-260,-130,520,251,j==8?W:'#3164b8',15)
 if(K=='Hmail'){line([[-260,-130],[0,16],[260,-130]],B,4);box(135,-100,75,57,Y);txt('FRESNO',0,67,29,B,390,'center','500')}
 else{box(-210,-59,77,57,Y,12);txt(N==96?'PAYMENT  05':'BANKAMERICARD',212,62,39,B,420,'right')}
 C.restore()})}
}
function pulses(){
 title()
 for(let j=0;j<19;j++){let yy=259+j*34,x=1020;line([[x,yy],[1780,yy]],'#6996cf4d',2)
 for(let l=0;l<3;l++){let z=(j*.285+t*(.24+j*.024)+l/3)%1;box(x+680*z,yy-3,15+(j*7%51),6,l?A:Y,3)}}
}
function lists(){
 let arr=({15:['01   The experiment','02   Shared ownership','03   The payment','04   Revenue','05   UPI'],74:['01    Payment volume','02    Messages','03    International'],113:['01   Instant payments','02   Digital wallets','03   Stablecoins','04   Regulation'],109:['SEP    Visa','DEC    Mastercard'],119:['INDIA    August 2025','GLOBAL    FY25 average'],35:['Disputes','Processing delays','No common standards'],36:['100+ banks','Multiple rulebooks','One crisis'],104:['Banks need merchants','Merchants need users','Users need acceptance']})[N]
 if(!arr)return pulses()
 title()
 arr.forEach((v,j)=>{let y=530+(j-(arr.length-1)*.5)*125,a=ease(1.35*t-j*.38)
 alpha(a,()=>{txt(v,1005+90*(1-a),y,47,j%2?W:A,779,'left','600');box(1006,y+57,779*a,2,'#6687b9')})})
}
function qr(){
 title()
 let x=1160,y=300;box(x-36,y-36,550,550,W,15)
 for(let j=0;j<28;j++)for(let l=0;l<28;l++)if(Math.sin(j*70+l*34)>.02)box(x+17*j,y+17*l,17,17,B)
 for(let [a,b] of [[0,0],[20,0],[0,20]])for(let j=0;j<4;j++)box(x+a*17+j*17,y+b*17+j*17,136-j*34,136-j*34,j%2?B:W)
 box(x-16,y+225*(1+Math.sin(2*t)),510,8,'#15aae6')
 txt('ILLUSTRATION',1396,861,24,A,500,'center','500')
}
function hyper(){
 if(['Hflow','Hcash','Hresponse'].includes(K))flow()
 else if(K=='Hclock')clock()
 else if(K=='Hstack'||K=='Hmail')stack()
 else if(K=='Hscan'||K=='Hindia'&&N==147)qr()
 else if(K=='Hend'){drawEarth();title('How It Works','Complex things. Simple explanations.',110,475,860);alpha(ease(t-1),()=>{box(139,752,351,90,Y,45);txt('SUBSCRIBE',315,797,41,B,288,'center')})}
 else if(K=='Hindia'||K=='Hspeed'&&[64,153].includes(N)){drawEarth();title()}
 else if(K=='Hnumber'||K=='Hrule'){ring(510,552,250,Y,6,e);txt(R.h,510,553,248,W,440,'center');title(R.sub,'BUSINESS LESSON',940,544,835)}
 else if(K=='Htoken'){title();for(let j=0;j<7;j++)txt(Array.from({length:16},(_,i)=>'0123456789'[Math.floor(t*8+i+j*21+Math.sin(i*j)*7+10)%10]).join(' '),1022,320+j*77,34,j===3?Y:'#83c3f9',770,'left','500')}
 else lists()
}
const position=MC.createSignal(0),revmap={
Mrev:[['2023','2024','2025'],[32.653,35.926,40]],
Mprofit:[['2023','2024','2025'],[17.273,19.743,20.058]],
Mcompare:[['Visa','Mastercard'],[40,32.8]],Mnet:[['Visa','Mastercard'],[20.058,14.968]],Mgrowth:[['Revenue','Net profit'],[11,2]],
Mfees:[['Service','Processing','International','Other'],[17.539,19.993,14.166,4.053]]}
function finance(){
 position(t)
 let a=MC.easeOutCubic(cap(position()*.8)),data=revmap[K]
 if(data){
 let [cats,vals]=data,w=800/vals.length,high=Math.max(...vals)
 let top=K=='Mrev'||K=='Mprofit'
 title(top?'$'+(a*high).toFixed(1)+'B':R.h,R.sub)
 txt(K=='Mgrowth'?'GROWTH    /    FY 2025':'USD BILLIONS    /    VISA'+(K=='Mnet'||K=='Mcompare'?' & MASTERCARD':''),1390,222,25,A,812,'center','500')
 for(let n=0;n<5;n++)line([[977,806-117*n],[1789,806-117*n]],'#5574a34f',2)
 let prev
 cats.forEach((cat,i)=>{
  let q=MC.easeInOutCubic(cap((position()-(K=='Mfees'?[1.3,5,7.1,9.6][i]:i*.26))/(top?1.06:1.34)))
  let v=vals[i],x=980+w*(i+.5),y=MC.map(806,806-455*v/high,q),color=i==vals.length-1?Y:'#367be0'
  box(x-w*.31,y,w*.62,806-y,color,6)
  let v2=new MC.Vector2(x,y)
  if(top&&N>80&&prev)line([[prev.x,prev.y],[x,y]],W,4)
  if(top&&N>80)dot(x,y,10,W)
  prev=v2
  txt(cat,x,879,36,W,w-18,'center','600')
  alpha(q*3,()=>txt((v*q).toFixed(K=='Mgrowth'?0:1)+(K=='Mgrowth'?'%':''),x,y-46,43,W,w-9,'center'))
 })
 }else if(K=='Msplit'||K=='Mbill'||K=='Mratio'){
 let bill=K=='Mbill',profit=K=='Mratio',vals=bill?[.98,.02]:profit?[.50145,.49855]:[.75,.10,.15],names=bill?['Restaurant     $98','Fees                $2']:profit?['Net income','Costs and taxes']:['Issuer          $1.50','Network       $0.20','Acquirer       $0.30']
 txt(R.h,110,310,91,W,925)
 let offset=-P/2
 vals.forEach((v,i)=>{
 let q=MC.easeOutCubic(cap((position()-(K=='Msplit'?[0,3.45,5.58][i]:i*.68))/1.25)),col=[A,Y,'#6592fb'][i]
 ring(1410,550,264,col,87,v*q,offset);offset+=v*P*2
 alpha(q,()=>{dot(146,494+104*i,15,col);txt(names[i],204,494+104*i,52,W,726,'left','500')})})
 txt(profit?'50.1%':bill?'$100':'$2',1410,552,108,W,388,'center')
 txt(profit?'FY 2025    /    NET MARGIN':'ILLUSTRATION    /    ACTUAL FEES VARY',116,874,34,Y,850,'left','500')
 }else if(K=='Mgross'){
 center('From fees to net revenue','Visa   /   FY 2025   •   USD billions')
 ;['$55.8B','− $15.8B','= $40B'].forEach((s,i)=>{let b=MC.easeOutCubic(cap(position()-i*1.1));alpha(b,()=>{txt(s,398+550*i,511+80*(1-b),113,i==1?Y:W,500,'center');txt(['Before incentives','Client incentives','Net revenue'][i],398+550*i,655,43,A,500,'center','600')})})
 }else{
 title(K=='Mavg'?'257.5B ÷ 12':'≈ '+(21.46*a).toFixed(1)+'B',R.sub)
 for(let i=0;i<12;i++){
 let b=MC.easeOutCubic(cap(position()*1.32-i*.23)),x=1110+(i%4)*177,y=348+Math.floor(i/4)*200
 ring(x,y,67,'#234678',8);ring(x,y,67,Y,9,b);txt(('0'+(i+1)).slice(-2),x,y,43,W,100,'center','500')}
 }
}
function chalk(){
 C.fillStyle='#fff9ea';C.fillRect(0,0,1920,1080);header(true)
 let s=({21:['Shops','Customers','Acceptance'],38:['Bank A','Shared network','Bank B'],52:['Authorise','Clear','Settle'],80:['Rewards','Spending','Fees'],93:['Value','Frequency','Geography'],122:['Customer','Bank account','Shop'],144:['Technology','Acceptance','Trust']})[N]
 let pts=[[364,580],[964,445],[1556,580]]
 txt(R.h,960,234,85,B,1650,'center')
 let pen=[0,0]
 function sketch(arr,z,col){
 if(z<=0)return;let seg=arr.slice(0,Math.ceil(cap(z)*arr.length));line(seg,col,8);pen=seg[seg.length-1]
 }
 pts.forEach(([x,y],i)=>{
 let b=u*4.8-i*1.17
 let curve=Array.from({length:132},(_,j)=>[x+(215+2*Math.sin(j*.3))*Math.cos(j*.05),y+109*Math.sin(j*.05)+Math.cos(j*.61)])
 sketch(curve,b*1.7,i===1?'#1857ad':'#172837');alpha(b*3,()=>txt(s[i],x,y,46,B,345,'center','600'))
 if(i<2){let [p,q]=pts[i+1];sketch(Array.from({length:61},(_,l)=>[x+219+(p-x-440)*l/60,y+(q-y)*l/60-29*Math.sin(l*P/60)]),(b-.61)*2,'#c25c14')
 if(b>1.08)line([[p-249,q-21],[p-215,q],[p-245,q+19]],'#c25c14',7)}
 })
 if([21,80,144].includes(N))sketch(Array.from({length:120},(_,l)=>[1530-l*9.6,695+137*Math.sin(l*P/120)]),(u-.7)*5,'#1857ad')
 txt(R.sub,960,937,49,'#163f81',1600,'center','600')
 if(u<.84){C.save();C.translate(...pen);C.rotate(-.72);box(-9,-9,18,40,B);box(-18,22,36,177,'#e0b833',5);box(-16,170,32,37,B);C.restore()}
}
function paint(x,n){
 R={...x};K=x.key;N=x.n;u=n/x.frames
 __player.renderSeek((x.start+n+.01)/30)
 t=Math.max(0,model.t-x.start/30)
 if(Math.abs(t-n/30)>.035)throw Error('seek '+t+' '+n/30)
 e=ease(t*1.45)
 function change(sec,h,s){if(t>=sec){R.h=h;R.sub=s;e=ease((t-sec)*2.2)}}
 switch(x.id){
 case 2:change(4.5,'The issuer decides','The customer’s bank checks the request');break
 
 case 25:break
 case 77:change(5.6,'United States','Merchants contest fees in court');change(9.3,'India','Bank payments on UPI');break
 case 69:change(4.8,'Different coverage','UPI also counts transfers between people');change(8.9,'Scale, not share','Two different ways to count payments');break
 case 3:change(3.1,'Visa','The network connects the banks');break
 case 14:change(4.6,'Up to $500','The original credit line');change(8.4,'A fee per sale','Paid by participating stores');break
 case 15:change(7,'Late payments','The risk of unpaid balances');break
 case 32:change(4.7,'The issuer','Visa routes the request to the bank');change(6.9,'Risk checks','Card validity   •   Credit   •   Fraud');change(10.9,'The answer','Sent back to the terminal');break
 case 33:if(t<6.2){K='Hflow';N=51}else change(6.2,'03   Settlement','Funds move between institutions');break
 case 35:change(5.7,'175 million+','Merchant locations');change(10,'200+','Countries and territories');break
 case 36:change(5.7,'≈ 8,166','Processed transactions per second');break
 case 53:change(6.3,'Across borders','Extra fees can apply even in one currency');break
 case 73:change(7.6,'One code','Different ways to pay');break
 case 75:change(6,'Conversion costs','Moving money across borders');break
 case 86:R.h='257.5 billion';break
 }
 if((x.id==4&&t>5.7)||(x.id==49&&t>5.2)||(x.id==61&&t>5.4)){
 let delay=x.id==4?5.7:x.id==49?5.2:5.4
 if(x.id==4&&t>8.3){K='Hclock';N=10;R.h='$55 million';R.sub='Average daily net income';e=ease(t-8.3)}
 else {K=x.id==61?'Mnet':'Mprofit';R.h='Net income';R.sub='FY 2025   /   Net income';t-=delay;N=87}}
 
 C.drawImage(bg,0,0);header()
 if(K[0]=='W')chalk()
 else if(K[0]=='M')finance()
 else if(K[0]=='K')kinetic()
 else if(K[0]=='T')objectScene()
 else hyper()
 if(n<6)alpha((1-n/6)*.48,()=>box(0,0,1920,1080,'black'))
 if(N==162&&u>.89)alpha((u-.89)/.1,()=>box(0,0,1920,1080,'black'))
 return can.toDataURL('image/jpeg',.92).split(',')[1]
}
