/* Scholarship Deadline Wire — deadline calendar: live countdowns + filters.
   Countdowns are computed from the closing dates printed in the posts. */
(function(){
  var rows=Array.prototype.slice.call(document.querySelectorAll('#cal-table tbody tr'));
  if(!rows.length)return;
  function badge(el,d){
    var now=new Date(); now.setHours(0,0,0,0);
    var parts=d.split('-'), end=new Date(+parts[0],+parts[1]-1,+parts[2]);
    var days=Math.round((end-now)/86400000);
    if(days<0){el.textContent='Closed';el.classList.add('is-closed');}
    else if(days===0){el.textContent='Closes today';el.classList.add('is-today');}
    else if(days===1){el.textContent='1 day left';el.classList.add('is-soon');}
    else{el.textContent=days+' days left'; if(days<=14)el.classList.add('is-soon');}
  }
  rows.forEach(function(r){
    var b=r.querySelector('[data-countdown]');
    if(b)badge(b,r.getAttribute('data-deadline'));
  });
  var mSel=document.getElementById('cal-month'),lSel=document.getElementById('cal-level'),
      empty=document.getElementById('cal-empty');
  function apply(){
    var m=mSel?mSel.value:'', l=lSel?lSel.value:'', visible=0;
    rows.forEach(function(r){
      var ok=(!m||r.getAttribute('data-month')===m)&&
             (!l||(','+r.getAttribute('data-levels')+',').indexOf(','+l+',')>-1);
      r.style.display=ok?'':'none'; if(ok)visible++;
    });
    if(empty)empty.hidden=visible>0;
  }
  if(mSel)mSel.addEventListener('change',apply);
  if(lSel)lSel.addEventListener('change',apply);
})();
