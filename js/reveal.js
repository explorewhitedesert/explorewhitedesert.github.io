<script>
(function(){
  var nav=document.querySelector('.nav');
  if(nav){var f=function(){nav.classList.toggle('scrolled',window.scrollY>40)};window.addEventListener('scroll',f,{passive:true});f();}
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    document.querySelectorAll('.reveal').forEach(function(el){io.observe(el)});
  }else{document.querySelectorAll('.reveal').forEach(function(el){el.classList.add('in')})}
})();
</script>
<script src="/site.js?v=20261208b" defer></script>
<script data-goatcounter="https://explorewhitedesert-github.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script><script src="/js/lead-track.js" defer></script><script src="/js/engage.js?v=20261208a" defer></script>
<script src="/js/wa-track.js" defer></script><!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "29dede211f6341a68834432f0d15b7bf"}}'></script><!-- End Cloudflare Web Analytics -->
