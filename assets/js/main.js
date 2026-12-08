(function(){
  var b=document.querySelector('.burger');
  if(b){b.addEventListener('click',function(){
    var o=document.body.classList.toggle('nav-open');
    b.setAttribute('aria-expanded',o?'true':'false');
  });}
  // reveal on scroll
  var els=document.querySelectorAll('.reveal');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{rootMargin:'0px 0px -60px 0px'});
    els.forEach(function(el){io.observe(el);});
  }else{els.forEach(function(el){el.classList.add('in');});}
  // quote form -> opens an email to the business with the details filled in
  document.querySelectorAll('form.form').forEach(function(f){
    f.addEventListener('submit',function(ev){
      ev.preventDefault();
      if(!f.reportValidity())return;
      var d=new FormData(f),lines=[];
      ['name','phone','email','suburb','appliance','brand','message'].forEach(function(k){
        var v=d.get(k);if(v)lines.push(k.charAt(0).toUpperCase()+k.slice(1)+': '+v);
      });
      var subj='Repair quote request - '+(d.get('appliance')||'Appliance')+' - '+(d.get('suburb')||'Canberra');
      window.location.href='mailto:bill@fyshwickappliancesrepair.com.au?subject='+encodeURIComponent(subj)+'&body='+encodeURIComponent(lines.join('\n')+'\n\n(Photos of the appliance can be attached to this email or texted to 0401 756 670.)');
      var ok=f.querySelector('.form-ok');if(ok)ok.style.display='block';
    });
  });
  var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
})();
