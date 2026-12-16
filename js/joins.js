/* Join explorer: shows which rows each join type keeps. */
(function(){
var box=document.getElementById('join-explorer'); if(!box)return;
var ORDERS=[['A-101','West','$120'],['A-102','East','$80'],['A-103','West','$45'],['A-104','South','$200'],['A-105','Central','$60'],['A-106','East','$95']];
var RETURNS=[['A-102','Yes'],['A-105','Yes'],['A-999','Yes']];
var INFO={
 inner:['Inner join','Keeps only rows that match in <b>both</b> tables. Four orders were never returned, so they vanish, and the stray return A-999 has no order, so it vanishes too. A return rate on this would be 100%.'],
 left:['Left join','Keeps <b>every row from the left table</b> (Orders) and adds the return info where it matches. Orders that weren\'t returned get a blank. This is the one you want for a return rate: 2 of 6 orders, 33%.'],
 right:['Right join','The mirror image: keeps <b>every row from the right table</b> (Returns). You get the two matched orders plus A-999, a return with no order details. Useful for finding returns that don\'t match any order.'],
 full:['Full outer join','Keeps <b>everything from both tables</b>, matched where it can, blank where it can\'t. Good for checking what didn\'t line up; rarely what you chart.']
};
var res=box.querySelector('.je-result'),txt=box.querySelector('.je-text'),btns=box.querySelectorAll('.je-btns button');
function cell(v,blank){return '<td'+(blank?' class="je-null"':'')+'>'+(blank?'null':v)+'</td>';}
function draw(kind){
  var rows=[],ids=RETURNS.map(function(r){return r[0];}),oids=ORDERS.map(function(o){return o[0];});
  ORDERS.forEach(function(o){var i=ids.indexOf(o[0]);
    if(i>=0)rows.push([o,RETURNS[i]]); else if(kind==='left'||kind==='full')rows.push([o,null]);});
  RETURNS.forEach(function(r){if(oids.indexOf(r[0])<0&&(kind==='right'||kind==='full'))rows.push([null,r]);});
  var h='<table class="je-table"><tr><th>Order ID</th><th>Region</th><th>Sales</th><th>Returned</th></tr>';
  rows.forEach(function(p){var o=p[0],r=p[1];
    h+='<tr>'+(o?cell(o[0]):cell(r[0]))+cell(o&&o[1],!o)+cell(o&&o[2],!o)+cell(r&&r[1],!r)+'</tr>';});
  h+='</table><p class="je-count">'+rows.length+' rows</p>';
  res.innerHTML=h; txt.innerHTML='<b>'+INFO[kind][0]+':</b> '+INFO[kind][1];
  btns.forEach(function(b){var on=b.dataset.kind===kind;b.classList.toggle('on',on);b.setAttribute('aria-pressed',on);});
}
btns.forEach(function(b){b.addEventListener('click',function(){draw(b.dataset.kind);});});
draw('left');
})();
