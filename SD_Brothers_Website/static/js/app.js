// Theme switcher + persistence
document.addEventListener('DOMContentLoaded', function(){
  const select = document.getElementById('themeSelect');
  const current = localStorage.getItem('sd_theme') || 'premium';
  select.value = current;

  select.addEventListener('change', function(){
    const theme = select.value;
    localStorage.setItem('sd_theme', theme);
    const href = '/static/css/' + (theme === 'premium' ? 'premium.css' : theme === 'minimal' ? 'minimal.css' : 'youthful.css');
    // reload with new CSS
    let link = document.querySelector('link[rel=stylesheet][href*="css/"]');
    if (link) link.href = href;
    else {
      const l = document.createElement('link');
      l.rel = 'stylesheet'; l.href = href; document.head.appendChild(l);
    }
  });

  // small animation for hero CTA
  const ctas = document.querySelectorAll('.btn.primary');
  ctas.forEach(b => {
    b.addEventListener('mouseenter', ()=> b.classList.add('hovered'));
    b.addEventListener('mouseleave', ()=> b.classList.remove('hovered'));
  });
});
