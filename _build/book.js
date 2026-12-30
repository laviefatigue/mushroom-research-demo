(function(){
var book=document.getElementById('book'),
    strip=document.querySelector('.strip ol'),
    target=null,
    spreads=[].slice.call(book.querySelectorAll('.spread')),
    links=[].slice.call(document.querySelectorAll('.strip a')),
    rail=document.getElementById('rail'),
    where=document.getElementById('where'),
    prev=document.getElementById('prev'),
    next=document.getElementById('next'),
    cue=document.getElementById('scroll-cue'),
    fade=document.getElementById('scroll-fade'),
    cur=-1;

function stacked(){return window.matchMedia('(max-width:860px)').matches}
function idx(){return target!==null?target:here()}
function here(){
  if(stacked()){
    var k=0,mid=book.getBoundingClientRect().top+book.clientHeight*0.35;
    spreads.forEach(function(sp,i){if(sp.getBoundingClientRect().top<=mid)k=i});
    return k;
  }
  return Math.max(0,Math.min(spreads.length-1,Math.round(book.scrollLeft/Math.max(1,book.clientWidth))));
}

function hasMoreBelow(sp){
  var inner=sp.querySelector('.inner');
  if(!inner)return (sp.scrollHeight-sp.scrollTop-sp.clientHeight)>28;
  var spBottom=sp.getBoundingClientRect().bottom;
  var kids=inner.children,maxB=0;
  for(var i=0;i<kids.length;i++){
    var el=kids[i];
    if(el.hidden||el.tagName==='SCRIPT')continue;
    var b=el.getBoundingClientRect().bottom;
    if(b>maxB)maxB=b;
  }
  return (maxB-spBottom)>14;
}

function updateCue(){
  if(!cue&&!fade)return;
  var more=false;
  if(stacked()){
    more=(book.scrollHeight-book.scrollTop-book.clientHeight)>28;
  }else{
    var sp=spreads[idx()];
    if(sp)more=hasMoreBelow(sp);
  }
  if(cue)cue.hidden=!more;
  if(fade)fade.hidden=!more;
}

function applyState(i){
  if(i!==cur){
    cur=i;
    links.forEach(function(a,k){
      if(k===i){
        a.setAttribute('aria-current','true');
        var li=a.parentNode,l=li.offsetLeft,w=li.offsetWidth;
        if(l<strip.scrollLeft||l+w>strip.scrollLeft+strip.clientWidth){
          strip.scrollLeft=l-(strip.clientWidth-w)/2;
        }
      }else{
        a.removeAttribute('aria-current');
      }
    });
    rail.style.width=(spreads.length>1?(i/(spreads.length-1))*100:100)+'%';
    where.textContent=String(i).padStart(2,'0')+' / '+String(spreads.length-1).padStart(2,'0')+'  '+(spreads[i].getAttribute('data-title')||'');
    prev.disabled=i===0;
    next.disabled=i===spreads.length-1;
    if(history.replaceState)history.replaceState(null,'','#'+spreads[i].id);
  }
  updateCue();
}

var targetTimer;
function go(i,smooth){
  i=Math.max(0,Math.min(spreads.length-1,i));
  clearTimeout(targetTimer);
  if(stacked()){
    target=null;
    book.scrollTo({top:spreads[i].offsetTop,behavior:'instant'});
    applyState(i);
    return;
  }
  if(Math.abs(i-here())>2)smooth=false;
  target=i;
  applyState(i);
  book.scrollTo({left:i*book.clientWidth,behavior:smooth===false?'instant':'smooth'});
  if(smooth===false){target=null;mark()}
  else{targetTimer=setTimeout(function(){target=null;mark()},800)}
  setTimeout(updateCue,120);
}

function mark(){
  var i=here();
  if(target!==null&&i!==target)return;
  clearTimeout(targetTimer);
  target=null;
  applyState(i);
}

var t;
book.addEventListener('scroll',function(){
  if(stacked())updateCue();
  clearTimeout(t);
  t=setTimeout(mark,100);
},{passive:true});

book.addEventListener('scrollend',function(){clearTimeout(targetTimer);target=null;mark()});
book.addEventListener('pointerdown',function(){clearTimeout(targetTimer);target=null},{passive:true});
spreads.forEach(function(sp){sp.addEventListener('scroll',updateCue,{passive:true})});

if(cue){
  cue.addEventListener('click',function(){
    if(stacked()){
      book.scrollBy({top:Math.round(book.clientHeight*0.72),behavior:'smooth'});
      return;
    }
    var sp=spreads[idx()];
    if(sp)sp.scrollBy({top:Math.round(sp.clientHeight*0.72),behavior:'smooth'});
  });
}

links.forEach(function(a,k){
  a.addEventListener('click',function(e){e.preventDefault();go(k)});
});
prev.addEventListener('click',function(){go(idx()-1)});
next.addEventListener('click',function(){go(idx()+1)});

document.addEventListener('keydown',function(e){
  if(stacked())return;
  var tg=e.target;
  if(tg&&(tg.tagName==='INPUT'||tg.tagName==='SELECT'||tg.tagName==='TEXTAREA'))return;
  if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();go(idx()+1)}
  else if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();go(idx()-1)}
  else if(e.key==='Home'){e.preventDefault();go(0)}
  else if(e.key==='End'){e.preventDefault();go(spreads.length-1)}
});

// Smart wheel: let vertically scrollable spreads scroll naturally; turn pages on flat spreads
var lock=false;
book.addEventListener('wheel',function(e){
  if(stacked())return;
  if(Math.abs(e.deltaX)>Math.abs(e.deltaY))return;
  var s=spreads[idx()];
  if(!s)return;
  var canV=s.scrollHeight>s.clientHeight+6;
  if(canV)return;
  if(Math.abs(e.deltaY)<12)return;
  e.preventDefault();
  if(lock)return;
  lock=true;
  go(idx()+(e.deltaY>0?1:-1));
  setTimeout(function(){lock=false},520);
},{passive:false});

window.addEventListener('resize',function(){
  go(cur<0?0:cur,false);
  updateCue();
});

var h=location.hash.slice(1),start=0;
spreads.forEach(function(s,k){
  if(s.id===h)start=k;
  else if(h&&s.querySelector('#'+CSS.escape(h)))start=k;
});
go(start,false);
mark();

// ---- Live Unit-Economics Calculator (#calc) ----
(function(){
  var defaultsEl=document.getElementById('calc-defaults');
  var out=document.getElementById('calc-out');
  if(!defaultsEl||!out)return;
  var D=JSON.parse(defaultsEl.textContent);
  function v(id){return parseFloat(document.getElementById(id).value)}
  function money(x){var s=Math.round(Math.abs(x)).toLocaleString('en-US');return (x<0?'-$':'$')+s}
  function setTile(id,val,cls){
    var el=document.getElementById(id);
    if(!el)return;
    el.textContent=val;
    el.className='ck-val'+(cls?' '+cls:'');
  }
  function run(){
    var lb=v('i-lb'),own=v('i-own')===1,chef=v('i-chef')/100,cp=v('i-cp'),dp=v('i-dp'),y=v('i-y'),rtf=v('i-rtf'),lease=v('i-lease')===1;
    document.getElementById('o-lb').textContent=lb+' lb';
    document.getElementById('o-chef').textContent=Math.round(chef*100)+'%';
    var good=y*(1-D.contam),
        blocks=Math.ceil(lb/good),
        rev=lb*(chef*cp+(1-chef)*dp),
        bc=blocks*(own?D.own_block:rtf),
        stall=chef<1?D.stall:0,
        cost=bc+lb*(D.pack+D.deliver)+stall+(lease?D.lease_week:0),
        c=rev-cost;
    var hrs=blocks*(own?D.min_own:D.min_rtf)/60+lb*D.min_per_lb/60+(chef<1?D.market_hours:0),
        tents=Math.ceil(blocks*D.fruit_weeks/D.per_tent),
        racks=own?Math.ceil(blocks*D.inc_weeks/D.per_rack):0,
        runs=own?Math.ceil(blocks/D.per_run):0,
        sq=(tents+racks)*D.sqft_rack+(own?D.sqft_work:40);
    var hrTxt=c>0?money(c/hrs)+'/hr':'Loses money';
    var hrCls=c>0?(c/hrs<15?'warn':'good'):'bad';
    var sqOver=sq>D.cap_sqft&&!lease;
    setTile('ck-net',money(c)+'/wk',c<0?'bad':'good');
    setTile('ck-yr',money(c*52)+'/yr',c<0?'bad':'good');
    setTile('ck-hr',hrTxt,hrCls);
    setTile('ck-sq',Math.round(sq)+' sq ft',sqOver?'bad':'');
    var rows=[
      ['Bags to start each week',blocks+' bags',''],
      ['Weekly gross sales',money(rev),''],
      ['Weekly operating costs',money(cost),''],
      ['Weekly net (before paying ourselves)',money(c),c<0?'bad big':'good big'],
      ['Annualized net (52 weeks)',money(c*52),c<0?'bad':'good'],
      ['Hands-on work each week',hrs.toFixed(1)+' hrs',''],
      ['Effective hourly pay',c>0?money(c/hrs)+' / hr':'loses money',c>0?(c/hrs<15?'warn':'good'):'bad'],
      ['Grow tents / racks / steam runs',tents+' / '+racks+' / '+runs,''],
      ['Floor space needed',Math.round(sq)+' sq ft'+(sqOver?' (over 600 sq ft cap)':''),sqOver?'bad':'']
    ];
    out.innerHTML=rows.map(function(r){return '<dt>'+r[0]+'</dt><dd class="'+r[2]+'">'+r[1]+'</dd>'}).join('');
  }
  [].forEach.call(document.querySelectorAll('#calc input,#calc select'),function(el){
    el.addEventListener('input',run);
    el.addEventListener('change',run);
  });
  run();
})();

// ---- Secondary View Switchers (.vbtn) ----
[].forEach.call(document.querySelectorAll('.vbtn'),function(b){
  b.addEventListener('click',function(){
    var v=b.getAttribute('data-view'),k=b.getAttribute('data-key');
    [].forEach.call(document.querySelectorAll('.vbtn[data-view="'+v+'"]'),function(x){
      x.setAttribute('aria-selected',x===b?'true':'false');
    });
    [].forEach.call(document.querySelectorAll('.vpane[data-view="'+v+'"]'),function(p){
      p.hidden=p.getAttribute('data-key')!==k;
    });
    updateCue();
  });
});

// ---- Interactive 384-Lead Finder (#finder) ----
(function(){
  var f=document.getElementById('finder');
  if(!f)return;
  var data=JSON.parse(document.getElementById('leads-data').textContent);
  var tb=f.querySelector('tbody'),cnt=f.querySelector('.fcount'),ctl={};
  [].forEach.call(f.querySelectorAll('[data-f]'),function(el){ctl[el.getAttribute('data-f')]=el});
  function esc(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  var TL={A:'Tier A · Best',B:'Tier B · Gourmet',C:'Tier C · Local',D:'Tier D · Plain'};
  function run(){
    var t=ctl.t.value,m=parseFloat(ctl.m.value),k=ctl.k.value,q=ctl.q.value.trim().toLowerCase();
    var rows=data.filter(function(r){
      return t.indexOf(r.t)>=0&&r.m<=m&&(!k||r.k===k)&&(!q||(r.n+' '+r.c+' '+r.s+' '+r.d+' '+r.l).toLowerCase().indexOf(q)>=0);
    }).sort(function(a,b){return a.t.localeCompare(b.t)||a.m-b.m});
    cnt.textContent=rows.length+' of '+data.length+' leads';
    tb.innerHTML=rows.map(function(r){
      return '<tr><td class="n">'+r.m.toFixed(1)+' mi</td><th scope="row"><a href="'+esc(r.w)+'" rel="noopener noreferrer" target="_blank">'+esc(r.n)+'</a><small><span class="tierpill t'+r.t+'">'+TL[r.t]+'</span> '+esc(r.k)+(r.c?' · '+esc(r.c):'')+(r.s?' · <b>'+esc(r.s)+'</b>':'')+'</small></th><td class="q">'+(r.l?esc(r.l):'<span class="mute">—</span>')+'</td><td class="q">'+esc(r.d)+'</td></tr>';
    }).join('')||'<tr><td colspan="4" class="mute">No matches. Try widening distance or selecting "All 384 matched".</td></tr>';
    var box=f.querySelector('.ftable');
    if(box)box.scrollTop=0;
  }
  ['change','input'].forEach(function(ev){
    [].forEach.call(f.querySelectorAll('[data-f]'),function(el){el.addEventListener(ev,run)});
  });
  run();
})();

// ---- Filterable 56-Source Index & Citation Jumps ----
(function(){
  var f=document.querySelector('.srcf');
  if(!f)return;
  var sel=f.querySelector('[data-sf="t"]'),
      q=f.querySelector('[data-sf="q"]'),
      cnt=f.querySelector('.fcount'),
      items=[].slice.call(f.querySelectorAll('.sources li'));
  function run(){
    var t=sel.value,s=q.value.trim().toLowerCase(),n=0;
    items.forEach(function(li){
      var ok=(!t||li.getAttribute('data-k')===t)&&(!s||li.textContent.toLowerCase().indexOf(s)>=0);
      li.hidden=!ok;
      if(ok)n++;
    });
    cnt.textContent=n+' of '+items.length+' sources';
  }
  sel.addEventListener('change',run);
  q.addEventListener('input',run);
  run();

  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="#src-"]');
    if(!a)return;
    e.preventDefault();
    sel.value='';
    q.value='';
    run();
    var id=a.getAttribute('href').slice(1);
    var el=document.getElementById(id);
    if(!el)return;
    var sp=el.closest('.spread');
    var spIdx=spreads.indexOf(sp);
    go(spIdx,false);
    items.forEach(function(li){li.classList.remove('cite-focus')});
    el.classList.add('cite-focus');
    var box=el.closest('.ftable');
    if(box){
      box.scrollTop=Math.max(0,el.offsetTop-box.offsetTop-box.clientHeight/3);
    }else if(sp&&!stacked()){
      sp.scrollTop=Math.max(0,el.offsetTop-sp.clientHeight/3);
    }
    el.setAttribute('tabindex','-1');
    el.focus({preventScroll:true});
  });
})();

// ---- Interactive Starter Cart ([data-buylist]) ----
[].forEach.call(document.querySelectorAll('[data-buylist]'),function(f){
  var id=f.getAttribute('data-buylist'),
      D=JSON.parse(document.getElementById(id+'-data').textContent),
      tb=f.querySelector('tbody'),
      cnt=f.querySelector('.fcount'),
      tot=f.querySelector('.btotals'),
      st=f.querySelector('[data-bstep]'),
      sc=[].slice.call(f.querySelectorAll('[data-bscale]'));
  function esc(s){return String(s==null?'':s).replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}
  function m(x){return '$'+Math.round(x).toLocaleString('en-US')}
  function host(u){try{return new URL(u).hostname.replace(/^www./,'')}catch(e){return 'link'}}
  function run(){
    var step=parseFloat(st.value),k={};
    sc.forEach(function(el){k[el.getAttribute('data-bscale')]=Math.max(0,parseFloat(el.value)||0)});
    var by={},sum=0,n=0;
    var rows=D.items.filter(function(r){return r.step<=step}).map(function(r){
      var q=r.per==='fixed'?r.qty:Math.ceil(r.qty*(k[r.per]==null?1:k[r.per]));
      var t=q*r.price;
      if(q>0){sum+=t;n++;by[r.step]=(by[r.step]||0)+t}
      return {r:r,q:q,t:t};
    }).filter(function(x){return x.q>0});
    tb.innerHTML=rows.map(function(x){
      var r=x.r,
          vtitle=r.vendor_full&&r.vendor_full!==r.vendor?' title="'+r.vendor_full+'"':'',
          link=r.url?'<a href="'+esc(r.url)+'" rel="noopener noreferrer" target="_blank"'+vtitle+'>'+(r.vendor||esc(host(r.url)))+'</a>':(r.vendor||'<span class="mute">Estimate</span>');
      if(r.alt)link+='<small><a href="'+esc(r.alt)+'" rel="noopener noreferrer" target="_blank">alt option</a></small>';
      var statusBadge=r.checked&&r.checked!=='unverified'
        ?'<span class="chk-tag ok">checked '+esc(r.checked)+'</span>'
        :'<span class="chk-tag est">price not confirmed</span>';
      var ntitle=r.note_full&&r.note_full!==r.note?' title="'+r.note_full+'"':'';
      return '<tr><th scope="row"><span class="bitem-name">'+r.item+'</span> '+statusBadge+'<small'+ntitle+'>'+(r.why?r.why:'')+(r.note?' · '+r.note:'')+'</small></th><td class="n">'+x.q+'</td><td class="n">'+m(r.price)+'</td><td class="n">'+m(x.t)+'</td><td class="vcol">'+link+'</td></tr>';
    }).join('');
    cnt.textContent=n+' items';
    tot.innerHTML=D.steps.filter(function(s){return s.value<=step}).map(function(s){
      return '<div><span class="kl">'+esc(s.label)+'</span><b>'+m(by[s.value]||0)+'</b></div>';
    }).join('')+'<div class="all"><span class="kl">Cumulative Total</span><b>'+m(sum)+'</b></div>';
    var box=f.querySelector('.ftable');
    if(box)box.scrollTop=0;
    updateCue();
  }
  st.addEventListener('change',function(){
    var s=D.steps.filter(function(x){return String(x.value)===st.value})[0];
    if(s&&s.set){
      sc.forEach(function(el){
        var k=el.getAttribute('data-bscale');
        if(s.set[k]!=null)el.value=s.set[k];
      });
    }
    run();
  });
  sc.forEach(function(el){
    el.addEventListener('input',run);
    el.addEventListener('change',run);
  });
  run();
});

// ---- Roadmap & Jump Links ([data-go]) ----
[].forEach.call(document.querySelectorAll('[data-go]'),function(a){
  a.addEventListener('click',function(e){
    var targetEl=document.getElementById(a.getAttribute('data-go'));
    var i=spreads.indexOf(targetEl);
    if(i>=0){e.preventDefault();go(i)}
  });
});

setTimeout(updateCue,250);
})();
