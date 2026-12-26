(() => {
  const header = document.querySelector('#site-header');
  const menu = document.querySelector('.menu-toggle');
  const nav = document.querySelector('#site-nav');
  const onScroll = () => header.classList.toggle('scrolled', window.scrollY > 115);
  onScroll(); window.addEventListener('scroll', onScroll, {passive:true});
  menu.addEventListener('click', () => {
    const open = menu.getAttribute('aria-expanded') === 'true';
    menu.setAttribute('aria-expanded', String(!open)); nav.classList.toggle('open', !open);
  });
  document.addEventListener('keydown', (event) => {
    if(event.key === 'Escape' && nav.classList.contains('open')) {
      menu.setAttribute('aria-expanded','false'); nav.classList.remove('open'); menu.focus();
    }
  });
  nav.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {menu.setAttribute('aria-expanded','false');nav.classList.remove('open')}));
  const motion=document.querySelector('.motion-button');
  motion.addEventListener('click', () => {
    const paused=motion.getAttribute('aria-pressed')==='true';
    motion.setAttribute('aria-pressed',String(!paused));motion.closest('.hero').classList.toggle('motion-paused',!paused);
    motion.setAttribute('aria-label',paused?motion.dataset.pause:motion.dataset.play);
    motion.title=paused?motion.dataset.pause:motion.dataset.play;
  });
  const button = document.querySelector('#reveal-contact');
  if(button) {
    const target=document.querySelector('#contact-details');
    const decode = (nums) => String.fromCharCode(...nums.map(n=>n^37));
    button.addEventListener('click', () => {
      const shown = button.getAttribute('aria-expanded')==='true';
      if(shown){target.hidden=true;target.replaceChildren();}
      else {
        const email=decode([76,75,67,74,101,83,76,70,81,74,87,76,74,75,11,64,80]);
        const phone=decode([14,17,23,21,5,18,23,29,5,22,28,28,5,22,22,16]);
        const make = (label,value,url) => {
          const p=document.createElement('p'), span=document.createElement('span'), a=document.createElement('a');
          span.textContent=label;a.textContent=value;a.href=url;p.append(span,a);return p;
        };
        target.append(make(button.dataset.email,email,'mailto:'+email),make(button.dataset.phone,phone,'tel:'+phone.replaceAll(' ','')));
        target.hidden=false;
      }
      button.setAttribute('aria-expanded',String(!shown));
      button.replaceChildren(document.createTextNode(shown?button.dataset.show:button.dataset.hide));
      const mark=document.createElement('span');mark.setAttribute('aria-hidden','true');mark.textContent=shown?'+':'−';button.append(mark);
    });
  }
  const notice=document.querySelector('#cookie-notice');
  const dialog=document.querySelector('#cookie-dialog');
  const key='victorion.preference.v1';
  const year=365*24*60*60*1000;
  let acknowledged=false;
  try {const stamp=Number(localStorage.getItem(key));acknowledged=Number.isFinite(stamp)&&stamp>0&&Date.now()-stamp<year&&stamp<=Date.now();if(!acknowledged)localStorage.removeItem(key);} catch {}
  notice.hidden=acknowledged;
  document.querySelectorAll('[data-open-cookies]').forEach(x=>x.addEventListener('click',()=>{if(!dialog.open)dialog.showModal()}));
  document.querySelectorAll('[data-close-cookies]').forEach(x=>x.addEventListener('click',()=>dialog.close()));
  document.querySelectorAll('[data-ack]').forEach(x=>x.addEventListener('click',()=>{
    try{localStorage.setItem(key,String(Date.now()))}catch{}
    notice.hidden=true;if(dialog.open)dialog.close();
  }));
  document.querySelector('[data-reset-cookies]').addEventListener('click',()=>{
    try{localStorage.removeItem(key)}catch{}
    notice.hidden=false;if(dialog.open)dialog.close();
  });
})();
