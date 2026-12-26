// 固定主角：頭像那顆橘色螺絲（加眼睛和手）。mood: calm / look / shock / think
const hero=(X,Y,s,g,mood='calm',look=0,pt=null)=>{x.save();x.translate(X,Y+Math.sin(g*5)*4);x.scale(s,s);const sh=mood=='shock';if(sh)x.translate(Math.sin(g*60)*3,0);
 const O='#1a0502';x.lineJoin=x.lineCap='round';
 const arm=(sx,ax,ay)=>{x.beginPath();x.moveTo(sx*30,30);x.quadraticCurveTo(sx*70,(30+ay)/2+20,ax,ay);x.lineWidth=26;x.strokeStyle=O;x.stroke();x.lineWidth=13;x.strokeStyle='#ff5a2b';x.stroke();x.beginPath();x.arc(ax,ay,15,0,7);x.fillStyle='#ffd84d';x.fill();x.lineWidth=7;x.strokeStyle=O;x.stroke()};
 if(sh){arm(-1,-104,-52);arm(1,104,-52)}else if(mood=='think'){arm(-1,-66,62);arm(1,44,-18)}else{const w=Math.sin(g*7)*8;arm(-1,-92,10+w);arm(1,92,10-w)}
 for(const k of[-1,1]){x.beginPath();x.moveTo(k*13,130);x.lineTo(k*15,158);x.lineWidth=24;x.strokeStyle=O;x.stroke();x.lineWidth=11;x.strokeStyle='#ff5a2b';x.stroke()}
 const P=new Path2D('M-62 -118h124l26 42-26 42h-124l-26-42z M-38 -34h76v140l-38 34-38-34z');x.lineWidth=24;x.strokeStyle=O;x.stroke(P);x.fillStyle='#ff5a2b';x.fill(P);x.fillStyle='#ff9a6b';x.fillRect(-56,-108,20,60);
 x.strokeStyle='#8f2306';x.lineWidth=11;for(let i=0;i<3;i++){x.beginPath();x.moveTo(-32,26+i*32);x.lineTo(32,40+i*32);x.stroke()}
 const er=sh?25:20,bl=!sh&&((g+1)%2.6)<.12;for(const k of[-1,1]){x.beginPath();x.ellipse(k*25,-78,er,bl?3:er,0,0,7);x.fillStyle='#fff';x.fill();x.lineWidth=6;x.strokeStyle=O;x.stroke();if(!bl){x.beginPath();x.arc(k*25+look*9,-78+(sh?0:2),sh?7:10,0,7);x.fillStyle=O;x.fill()}}
 x.beginPath();if(sh){x.ellipse(0,-34,11,14,0,0,7);x.fillStyle=O;x.fill()}else{x.moveTo(-12,-44);x.quadraticCurveTo(0,mood=='think'?-48:-34,12,-44);x.lineWidth=6;x.stroke()}
 x.restore()};
