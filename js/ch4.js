/* Chapter 4: interactive versions of the NorthStar figures. Fictional data. */
(function(){
var NS='http://www.w3.org/2000/svg';
function el(t,a,txt){var e=document.createElementNS(NS,t);for(var k in a)e.setAttribute(k,a[k]);if(txt!=null)e.textContent=txt;return e;}
var PINK='#FF3D8A',PINKT='#D61F69',GRAY='#C9CED6',INK='#14181D',MUTED='#5A626C';

/* ---- Figure 1: one dashboard, many audiences (filter + tooltip) ---- */
var STORES={
 Northwest:{m1:14,title:'Northwest: app sign-ups nearly doubled in six months',s:[['Portland Pearl',31],['Seattle Ballard',29],['Tacoma Mall',27],['Spokane North',26],['Bellevue',25],['Eugene',24],['Boise',22],['Salem',21]]},
 Southeast:{m1:22,title:'Southeast: sign-ups fell by half in six months',s:[['Atlanta Midtown',15],['Charlotte',13],['Nashville',12],['Raleigh',11],['Orlando',10],['Tampa',10],['Birmingham',9],['Savannah',8]]},
 Midwest:{m1:18,title:'Midwest: sign-ups held steady, around 19%',s:[['Chicago Loop',22],['Minneapolis',21],['Madison',20],['Milwaukee',19],['Columbus',19],['Indianapolis',18],['Detroit',17],['St. Louis',16]]},
 Northeast:{m1:18,title:'Northeast: sign-ups flat, about 18%',s:[['Boston Back Bay',21],['Brooklyn',20],['Providence',19],['Hartford',18],['Philadelphia',18],['Albany',17],['Newark',16],['Portland ME',15]]}
};
var M6={Northwest:26,Southeast:11,Midwest:19,Northeast:18};
var box=document.getElementById('ifig-filter');
if(box){
  var sel=box.querySelector('select'),title=box.querySelector('.ifig-title'),svg=box.querySelector('svg'),tip=box.querySelector('.ifig-tip');
  function draw(){
    var r=sel.value,d=STORES[r],W=640,x0=150,sc=13,bh=26,gap=10;
    title.textContent=d.title;
    while(svg.firstChild)svg.removeChild(svg.firstChild);
    svg.setAttribute('viewBox','0 0 '+W+' '+(d.s.length*(bh+gap)+30));
    d.s.forEach(function(st,i){
      var y=i*(bh+gap)+4,first=i===0,last=i===d.s.length-1;
      var col=(r==='Southeast'?last:first)?PINK:GRAY;
      svg.appendChild(el('text',{x:x0-10,y:y+18,'text-anchor':'end','font-size':14,fill:INK},st[0]));
      var b=el('rect',{x:x0,y:y,width:st[1]*sc,height:bh,rx:3,fill:col,tabindex:0,role:'img','aria-label':st[0]+': '+st[1]+'% signed up'});
      b.style.cursor='pointer';
      var m1=Math.round(st[1]*d.m1/M6[r]);
      var rank=(i+1)+' of '+d.s.length+' in '+r;
      function show(e){
        tip.innerHTML='<b>'+st[0]+'</b><br>'+st[1]+'% of shoppers signed up in month 6, '+(st[1]>=m1?'up':'down')+' from '+m1+'% in month 1. '+rank+'.';
        tip.hidden=false;
        var bb=box.getBoundingClientRect(),rb=b.getBoundingClientRect();
        tip.style.left=Math.min(rb.right-bb.left+8,bb.width-250)+'px';tip.style.top=(rb.top-bb.top-8)+'px';
        b.setAttribute('stroke',INK);b.setAttribute('stroke-width','2');
      }
      function hide(){tip.hidden=true;b.removeAttribute('stroke');}
      b.addEventListener('mouseenter',show);b.addEventListener('mouseleave',hide);
      b.addEventListener('focus',show);b.addEventListener('blur',hide);
      b.addEventListener('click',function(e){e.stopPropagation();tip.hidden?show():hide();});
      svg.appendChild(b);
      svg.appendChild(el('text',{x:x0+st[1]*sc+6,y:y+18,'font-size':13,fill:MUTED},st[1]+'%'));
    });
    tip.hidden=true;
  }
  sel.addEventListener('change',draw);document.addEventListener('click',function(){tip.hidden=true;});
  draw();
}

/* ---- Figure 2: averages hide groups (switch views, click to highlight) ---- */
var REG={Northwest:[14,15,17,19,22,26],Southeast:[22,20,18,15,13,11],Midwest:[18,18,19,18,18,19],Northeast:[18,19,18,18,19,18]};
var box2=document.getElementById('ifig-groups');
if(box2){
  var svg2=box2.querySelector('svg'),btns=box2.querySelectorAll('.ifig-toggle button'),leg=box2.querySelector('.ifig-legend'),cap=box2.querySelector('.ifig-title');
  var mode='avg',hl=null;
  function X(i){return 70+i*100;} function Y(v){return 250-v*7.5;}
  function line(vals,col,w){var p=vals.map(function(v,i){return X(i)+','+Y(v);}).join(' ');return el('polyline',{points:p,fill:'none',stroke:col,'stroke-width':w,'stroke-linecap':'round','stroke-linejoin':'round'});}
  function draw2(){
    while(svg2.firstChild)svg2.removeChild(svg2.firstChild);
    [0,10,20,30].forEach(function(v){svg2.appendChild(el('line',{x1:60,x2:600,y1:Y(v),y2:Y(v),stroke:'#E7E7E2'}));svg2.appendChild(el('text',{x:50,y:Y(v)+4,'text-anchor':'end','font-size':12,fill:MUTED},v+'%'));});
    ['Month 1','2','3','4','5','6'].forEach(function(m,i){svg2.appendChild(el('text',{x:X(i),y:272,'text-anchor':'middle','font-size':12,fill:MUTED},m));});
    leg.innerHTML='';
    if(mode==='avg'){
      var avg=[0,1,2,3,4,5].map(function(i){var s=0;for(var r in REG)s+=REG[r][i];return s/4;});
      svg2.appendChild(line(avg,INK,3.5));
      svg2.appendChild(el('text',{x:X(5)+10,y:Y(avg[5])+4,'font-size':13,'font-weight':700,fill:INK},'All stores '+Math.round(avg[5])+'%'));
      cap.textContent='Chain average: nothing to see here';
      leg.textContent='Now switch to "By region."';
    } else {
      cap.textContent=hl?(hl+': '+REG[hl][0]+'% to '+REG[hl][5]+'% in six months'):'By region: two big moves that cancel out';
      Object.keys(REG).forEach(function(r){
        var big=(r==='Northwest'||r==='Southeast'),on=hl?hl===r:big;
        var col=on?(r==='Southeast'?PINK:'#0E8F78'):GRAY;
        svg2.appendChild(line(REG[r],col,on?3.5:2));
        if(on)svg2.appendChild(el('text',{x:X(5)+10,y:Y(REG[r][5])+4,'font-size':13,'font-weight':700,fill:r==='Southeast'?PINKT:'#0E8F78'},r+' '+REG[r][5]+'%'));
        var b=document.createElement('button');b.type='button';b.textContent=r;if(hl===r)b.className='on';
        b.addEventListener('click',function(){hl=(hl===r)?null:r;draw2();});
        leg.appendChild(b);
      });
    }
  }
  btns.forEach(function(b){b.addEventListener('click',function(){mode=b.dataset.mode;hl=null;btns.forEach(function(x){x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b);});draw2();});});
  draw2();
}
})();
