
document.getElementById('navbtn').addEventListener('click',()=>document.body.classList.toggle('nav-open'));
document.querySelectorAll('nav.toc a').forEach(a=>a.addEventListener('click',()=>document.body.classList.remove('nav-open')));
const links=[...document.querySelectorAll('nav.toc > ol > li > a')];
const obs=new IntersectionObserver(es=>{es.forEach(e=>{if(e.isIntersecting){links.forEach(l=>l.classList.toggle('active',l.getAttribute('href')==='#'+e.target.id));}})},{rootMargin:'-20% 0px -70% 0px'});
document.querySelectorAll('section.chapter').forEach(s=>obs.observe(s));
const KEY='gh300-guide-checks-v1';
const boxes=[...document.querySelectorAll('li.cb input')];
try{const saved=JSON.parse(localStorage.getItem(KEY)||'[]');boxes.forEach((b,i)=>{b.checked=!!saved[i];});}catch(e){}
boxes.forEach(b=>b.addEventListener('change',()=>{try{localStorage.setItem(KEY,JSON.stringify(boxes.map(x=>x.checked)));}catch(e){}}));

/* Template A 追加 JS: デスクトップではサイドバーの節一覧を最初から展開する（モバイルのドロワーは折りたたみのまま） */
if (window.matchMedia('(min-width:901px)').matches) document.querySelectorAll('nav.toc details').forEach(d => d.open = true);
