document.querySelectorAll('button[data-copy]').forEach(function(b){
  var t=b.textContent;
  b.addEventListener('click',function(){
    var p=document.getElementById(b.dataset.copy);
    function ok(){b.textContent='Copied ✓ نُسخ';setTimeout(function(){b.textContent=t},1500)}
    function sel(){var r=document.createRange();r.selectNodeContents(p);var s=getSelection();s.removeAllRanges();s.addRange(r)}
    if(navigator.clipboard){navigator.clipboard.writeText(p.textContent+'\n').then(ok,sel)}else{sel()}
  })});
