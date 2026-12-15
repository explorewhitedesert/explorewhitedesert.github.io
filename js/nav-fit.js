/* Keep the full desktop row when it fits; otherwise move the existing links
   into the site's localized More control. No links or labels are rewritten. */
(function(){
  var nav=document.querySelector('nav.nav');
  var row=nav&&nav.querySelector(':scope>.wrap,:scope>.nav-in');
  var links=row&&row.querySelector(':scope>.navlinks,:scope>.nav-links');
  if(!links||!window.matchMedia) return;
  var wide=matchMedia('(min-width:901px)');
  var overflow, frame=0;
  function makeMenu(){
    var menu=document.createElement('details'); menu.className='ewd-more-fit';
    var label=links.querySelector('details>summary')||nav.querySelector('.ewd-nav-btn');
    var summary=document.createElement('summary');
    if(!label||!label.textContent.trim()) return;
    summary.textContent=label.textContent.trim(); menu.appendChild(summary);
    var list=document.createElement('div'); list.className='ewd-more-fit-links';
    links.querySelectorAll('a[href]').forEach(function(a){list.appendChild(a.cloneNode(true));});
    menu.appendChild(list); row.insertBefore(menu,links);
    document.addEventListener('click',function(e){if(menu.open&&!menu.contains(e.target)) menu.open=false;});
    menu.addEventListener('keydown',function(e){if(e.key==='Escape'&&menu.open){menu.open=false;summary.focus();}});
    return menu;
  }
  function fit(){
    frame=0;
    var wasCompact=nav.hasAttribute('data-nav-compact');
    nav.removeAttribute('data-nav-compact');
    if(!wide.matches){if(overflow) overflow.open=false;return;}
    var rb=row.getBoundingClientRect(), nb=nav.getBoundingClientRect(), cs=getComputedStyle(row);
    var bounds={left:Math.max(rb.left,nb.left,0),right:Math.min(rb.right,nb.right,document.documentElement.clientWidth)};
    var left=bounds.left+parseFloat(cs.paddingLeft), right=bounds.right-parseFloat(cs.paddingRight);
    var boxes=[];
    var hidden=getComputedStyle(links).display==='none';
    Array.from(row.children).forEach(function(el){
      if(!el.matches('.brand,.navlinks,.nav-links,.nav-right,details.menu.lang,a.btn')) return;
      var b=el.getBoundingClientRect();if(b.width&&b.height) boxes.push(b);
    });
    boxes.sort(function(a,b){return a.left-b.left;});
    var tight=hidden||boxes.some(function(b,i){
      return b.left<left-1||b.right>right+1||(i&&b.left<boxes[i-1].right-1);
    });
    if(tight){
      overflow=overflow||makeMenu();
      if(overflow)nav.setAttribute('data-nav-compact','');
    } else if(wasCompact&&overflow){overflow.open=false;}
  }
  function schedule(){if(!frame)frame=requestAnimationFrame(fit);}
  fit();
  window.addEventListener('resize',schedule,{passive:true});
  window.addEventListener('load',schedule,{once:true});
  if(document.fonts&&document.fonts.ready)document.fonts.ready.then(schedule);
  if(window.ResizeObserver){
    var reflow=new ResizeObserver(schedule); reflow.observe(row);
    row.querySelectorAll(':scope>.brand,:scope>.nav-right,:scope>.menu.lang,:scope>a.btn,:scope>.nav-links,:scope>.navlinks').forEach(function(el){ reflow.observe(el); });
  }
})();
