/* Scholarship Deadline Wire — client-side post search over the generated index. */
(function(){
  var input=document.getElementById('wire-search'),box=document.getElementById('search-results');
  if(!input||!box)return;
  var posts=[];
  fetch('/assets/js/search-index.json').then(function(r){return r.json();}).then(function(d){posts=d;}).catch(function(){});
  function card(p){
    return '<a class="post-card" href="/posts/'+p.slug+'/">'+
      '<span class="card-cat">'+p.category+'</span>'+
      '<span class="card-title">'+p.title+'</span>'+
      '<span class="card-excerpt">'+p.excerpt+'</span>'+
      '<span class="card-go">Read the post \u2192</span></a>';
  }
  input.addEventListener('input',function(){
    var q=input.value.trim().toLowerCase();
    if(!q){box.innerHTML='';return;}
    var hits=posts.filter(function(p){
      return (p.title+' '+p.excerpt+' '+p.tags.join(' ')).toLowerCase().indexOf(q)>-1;
    });
    box.innerHTML=hits.length?hits.map(card).join(''):'<p class="muted">No posts match \u2014 try a programme name like CSC or Hungary.</p>';
  });
})();
