const $=id=>document.getElementById(id),topics=$('topics'),q=$('q'),kind=$('kind'),level=$('level'),saved=$('saved'),panel=$('panel'),detail=$('detail')
const icons={Guide:'M12 6Q7 2 2 5V19Q7 16 12 20Q17 16 22 19V5Q17 2 12 6V20',Tool:'M5 3H16L20 7V21H5ZM9 10H16M9 14H16M9 18H13',Lab:'M8 3H16M10 3V10L4 19Q3 21 6 21H18Q21 21 20 19L14 10V3M8 14H16',Dataset:'M3 6C3 1 21 1 21 6S3 11 3 6V18C3 23 21 23 21 18V6M3 12C3 17 21 17 21 12',Standard:'M12 2L21 6V11Q21 17 12 22Q3 17 3 11V6ZM8 11L11 14L16 9',bookmark:'M6 3H18V21L12 16L6 21Z'}
const icon=(key,fill=false)=>'<svg viewBox="0 0 24 24" width=21 height=21 stroke="currentColor" stroke-linejoin="round" stroke-width="1.7" fill="'+(fill?'currentColor':'none')+'"><path d="'+(icons[key]||icons.Tool)+'"/></svg>'
const colors={Guide:'#78b7ff',Tool:'#ff965f',Lab:'#5fdbb7',Dataset:'#cca1ff',Standard:'#f6cb77'}
let topic='',only=false,marks=new Set()
try{marks=new Set(JSON.parse(localStorage.getItem('hackindex-1')||'[]').filter(id=>catalog.some(r=>r[4]===id)))}catch{}
const unique=i=>[...new Set(catalog.map(r=>r[i]))]
for(const [s,i] of [[kind,2],[level,3]])for(const x of unique(i))s.add(new Option(x,x))
function render(){
saved.innerHTML=icon('bookmark',only)+' Saved '+marks.size;saved.classList.toggle('on',only);saved.setAttribute('aria-pressed',only)
const terms=q.value.toLowerCase().trim().split(/\s+/)
const matches=catalog.filter(r=>(!only||marks.has(r[4]))&&(!kind.value||kind.value===r[2])&&(!level.value||level.value===r[3])&&terms.every(t=>r.join(' ').toLowerCase().includes(t)))
topics.innerHTML='<small>TOPICS</small>'+['',...unique(1)].map(t=>'<button data-topic="'+t+'" class="'+(topic===t?'active':'')+'"><span>'+matches.filter(r=>!t||r[1]===t).length+'</span>'+(t||'All resources')+'</button>').join('')
let list=matches.filter(r=>!topic||r[1]===topic)
$('count').textContent=(only?'Saved':'Library')+' ('+list.length+')'
$('clear').classList.toggle('hide',!(topic||q.value||kind.value||level.value||only))
$('cards').innerHTML=list.map(r=>{
const [name,t,k,l,url,d]=r,i=catalog.indexOf(r),has=marks.has(url)
return '<article><div class=tools><div class=icon style="color:'+(colors[k]||'#f5b989')+'">'+icon(k)+'</div><span class=type>'+k+'</span><button data-save="'+i+'" class="mark '+(has?'marked':'')+'" aria-pressed="'+has+'" aria-label="Save '+name+'">'+icon('bookmark',has)+'</button></div><h3>'+name+'</h3><p>'+d+'</p><div class="tools bottom">'+l+'<button data-view="'+i+'">Details ↗</button></div></article>'
}).join('')||'<p>'+(only&&!marks.size?'Use the bookmark on a resource to save it here.':'No matches. Try fewer filters or a shorter search.')+'</p>'
}
topics.onclick=e=>{const b=e.target.closest('button');if(b){topic=b.dataset.topic;render()}}
$('cards').onclick=e=>{
let b=e.target.closest('button');if(!b)return
if(b.dataset.save){const id=catalog[b.dataset.save][4];if(marks.has(id))marks.delete(id);else marks.add(id);try{localStorage.setItem('hackindex-1',JSON.stringify([...marks]))}catch{}render();return}
let [n,t,k,l,u,d,a]=catalog[b.dataset.view];if(!u.startsWith('https://'))u='https://github.com/'+u
detail.innerHTML='<small>'+t+' · '+k+'</small><h2>'+n+'</h2><p>'+d+'</p><b>Start here</b><p>'+a+'</p><div class=links><a target="_blank" rel="noopener noreferrer" href="'+u+'">Open resource ↗</a></div>';panel.showModal()}
$('about').onclick=()=>{detail.innerHTML='<h2>About HackIndex</h2><p>These selected resources support authorized security assessments, practice and remediation. Levels are editorial estimates. Bookmarks stay in this browser.</p><p>The daily GitHub search lists unreviewed candidates separately. Review projects before installing anything.</p><div class=links><a href="https://github.com/mrdaynish/HackIndex/blob/main/DISCOVERIES.md" target="_blank" rel="noopener">Daily discoveries ↗</a><a href="https://github.com/mrdaynish/HackIndex" target="_blank" rel="noopener">GitHub ↗</a></div>';panel.showModal()}
saved.onclick=()=>{only=!only;render()};$('clear').onclick=()=>{topic=q.value=kind.value=level.value='';only=false;render()}
q.oninput=kind.onchange=level.onchange=render
document.onkeydown=e=>{if(e.key==='/'&&!panel.open&&document.activeElement!==q){e.preventDefault();q.focus()}}
render()
const canvas=document.querySelector('canvas'),c=canvas.getContext('2d')
function globe(){
const w=canvas.width=canvas.clientWidth*2,h=canvas.height=canvas.clientHeight*2,r=h*.57;c.translate(w*.55,h*.56);c.rotate(-.36)
for(let i=-36;i<=36;i++){let lat=i*Math.PI/73;for(let j=0;j<150;j++){
let a=j*Math.PI/75+.25*Math.sin(i/9),z=Math.cos(lat)*Math.cos(a);if(z<0)continue
let x=Math.cos(lat)*Math.sin(a),y=Math.sin(lat),wave=Math.sin(x*12+y*6)+Math.cos(y*13+z*7)+Math.sin(13*z+x*4)
c.fillStyle='rgba(255,131,63,'+(.2+.75*z)*(wave>0?1:.36)+')';c.beginPath();c.arc(x*r,y*r,wave>0?2.6:1.5,0,7);c.fill()}}
c.strokeStyle='#ff955677';c.lineWidth=1.7;for(const a of [.06,-.28]){c.beginPath();c.ellipse(0,0,r*1.46,r*.34,a,0,7);c.stroke()}
for(const a of [2.7,1.3,5.7]){c.beginPath();c.fillStyle='#ffc297';c.shadowColor='#ff7520';c.shadowBlur=24;c.arc(Math.cos(a)*r*1.46,Math.sin(a)*r*.34,6,0,7);c.fill()}}
globe();window.onresize=globe
