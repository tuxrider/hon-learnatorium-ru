(function(){
  var q=document.getElementById('q');
  var cards=[].slice.call(document.querySelectorAll('.card'));
  var shown0=cards.length;
  function filt(){
    var v=(q.value||'').trim().toLowerCase();
    if(!v){cards.forEach(function(e){e.classList.remove('hidden-by-search')});
      document.querySelectorAll('.section-cards').forEach(function(s){s.style.display=''});
      var n0=document.getElementById('shown'); if(n0)n0.textContent=shown0; return;}
    var shown=0;
    cards.forEach(function(c){
      var hit=(c.getAttribute('data-search')||'').indexOf(v)>=0;
      c.classList.toggle('hidden-by-search',!hit);
      if(hit)shown++;
    });
    document.querySelectorAll('.section-cards').forEach(function(s){
      var vis=[].slice.call(s.querySelectorAll('.card')).filter(function(c){return !c.classList.contains('hidden-by-search')}).length;
      s.style.display=vis?'':'none';
    });
    var n=document.getElementById('shown');if(n)n.textContent=shown;
  }
  if(q){q.addEventListener('input',filt);
    var m=location.hash.match(/[#&]q=([^&]+)/);if(m){q.value=decodeURIComponent(m[1]);filt();}
    if(document.getElementById('clear'))document.getElementById('clear').addEventListener('click',function(){q.value='';filt();q.focus();});}
  var tg=document.getElementById('showorig');
  if(tg){tg.addEventListener('change',function(){
    document.querySelectorAll('details').forEach(function(d){d.open=tg.checked;});});}
})();
