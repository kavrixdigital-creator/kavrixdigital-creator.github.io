(() => {
 const dlg=document.querySelector('dialog'),body=dlg.querySelector('#body'),title=dlg.querySelector('h2');
 const get=s=>body.querySelector(s);
 const choices=opts=>'<div class="choices">'+opts.map(x=>'<button>'+x+'</button>').join('')+'</div>';
 const info='<p class="notice">Simulation only. No real messages or transactions.</p>';
 const reply='<div id="response" role="status"></div>';
 function chat(){
   body.innerHTML=info+reply+choices(['Get a quote','Service information','Speak to a person'])+'<div id="extra"></div>';
   const output=get('#response'),extra=get('#extra');
   output.textContent='How can I help?';
   body.querySelectorAll('button').forEach((b,i)=>b.onclick=()=>{
     output.textContent=['Which service would you like a quote for?','We offer websites, automation and business systems.','A team member could take over this enquiry in a live integration.'][i];
     extra.innerHTML=i?'':choices(['Website','Automation','Custom system']);
     extra.querySelectorAll('button').forEach(x=>x.onclick=()=>{
       output.textContent=x.textContent+' enquiry ready for human review. The next step is to confirm requirements.';
       b.focus();extra.replaceChildren();
     });
   });
 }
 function shop(){
   const products=[['Sample winter textile',2599],['Sample velvet set',4000],['Sample printed collection',3300]],counts=[0,0,0];
   const money=n=>'PKR '+n.toLocaleString('en-PK');
   body.innerHTML=info+products.map(([name,price])=>'<div class="item"><span>'+name+'<br>'+money(price)+'</span><button aria-label="Remove '+name+'">−</button><output>0</output><button aria-label="Add '+name+'">+</button></div>').join('')+'<p id="total" role="status">Bag total · PKR 0</p><button id="order" disabled>Preview enquiry</button>'+reply;
   body.querySelectorAll('.item').forEach((row,i)=>row.querySelectorAll('button').forEach((b,j)=>b.onclick=()=>{
     counts[i]=Math.max(0,counts[i]+(j?1:-1));
     row.querySelector('output').textContent=counts[i];
     get('#total').textContent='Bag total · '+money(products.reduce((s,p,k)=>s+p[1]*counts[k],0));
     get('#order').disabled=!counts.some(Boolean);
     get('#response').textContent='';
   }));
   get('#order').onclick=()=>get('#response').textContent='Please confirm availability and price for '+products.map((p,i)=>counts[i]?p[0]+' × '+counts[i]:'').filter(Boolean).join(', ')+'.';
 }
 function flow(){
   body.innerHTML=info+'<label>Sample enquiry type<select id="kind"><option>Website quote</option><option>Cleaning quote</option><option>Course enquiry</option></select></label><label><input type="checkbox" id="consent"> Customer opts in to follow-up</label><button id="run">Run workflow</button>'+reply;
   get('#run').onclick=()=>get('#response').textContent=get('#kind').value+' captured and classified. '+(get('#consent').checked?'Consent confirmed. ':'')+'Ready for staff review. '+(get('#consent').checked?'Follow-up preview queued for review.':'Follow-up blocked. Consent is missing.');
   body.querySelectorAll('input,select').forEach(el=>el.onchange=()=>get('#response').textContent='');
 }
 function assistant(){
   const options={'Services':['Compare six services.','#services'],'Projects':['Explore the project notes.','#work'],'Live demos':['Try a simulation.','#demos'],'Get a quote':['Prepare your project brief.','project-planner/'],'Contact':['Choose email or WhatsApp.','#contact']};
   body.innerHTML='<p>Choose a topic to explore the portfolio. This is a guided menu.</p>'+choices(Object.keys(options))+reply+'<button id="reset">Start over</button>';
   const buttons=body.querySelectorAll('.choices button');
   buttons.forEach(b=>b.onclick=()=>{
     buttons.forEach(other=>other.setAttribute('aria-pressed',String(other===b)));
     const [label,url]=options[b.textContent],a=document.createElement('a');
     a.textContent=label;a.href=url;a.className='line';a.onclick=()=>dlg.close();
     get('#response').replaceChildren(a);
   });
   get('#reset').onclick=()=>{assistant();get('button').focus()};
 }
 const demos={chat,shop,flow,assistant};
 document.querySelectorAll('[data-demo]').forEach(b=>b.onclick=()=>{
   const key=b.dataset.demo;
   title.textContent={chat:'Business assistant',shop:'Fashion storefront',flow:'Lead workflow',assistant:'Portfolio assistant'}[key];
   demos[key]();dlg.showModal();dlg.scrollTop=0;dlg.querySelector('.close').focus();
 });
 dlg.querySelector('.close').onclick=()=>dlg.close();
 dlg.addEventListener('click',e=>{
   const r=dlg.getBoundingClientRect();
   if(e.target===dlg&&(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom))dlg.close();
 });
})();
