/* Scholarship Deadline Wire — client-side post search over the generated index. */
(function(){
  var input=document.getElementById('wire-search'),box=document.getElementById('search-results');
  if(!input||!box)return;
  var posts=[];
  fetch('/assets/js/search-index.json').then(function(r){return r.json();}).then(function(d){posts=d;}).catch(function(){});
  function card(p){
    var t=p.title.replace(/&/g,'&amp;').replace(/"/g,'&quot;');
    return '<div class="post-card"><a class="post-card-link" href="/posts/'+p.slug+'/">'+
      '<span class="card-cat">'+p.category+'</span>'+
      '<span class="card-title">'+p.title+'</span>'+
      '<span class="card-excerpt">'+p.excerpt+'</span>'+
      '<span class="card-go">Read the post \u2192</span></a>'+
      '<button class="save-btn" type="button" data-save-slug="'+p.slug+'" data-save-title="'+t+'" data-save-url="/posts/'+p.slug+'/" data-save-category="'+p.category+'" aria-pressed="false">Save</button></div>';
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
