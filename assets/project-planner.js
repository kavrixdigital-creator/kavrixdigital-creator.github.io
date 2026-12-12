'use strict';
const scopeData = {
 website: ['Business website / WordPress','Agree on key pages, responsive layout, content source, enquiry CTA and browser QA.'],
 store: ['E-commerce / WooCommerce','Review catalogue, product details, mobile browsing, cart and enquiry flow; confirm payment and fulfilment separately.'],
 search: ['SEO & site quality','Review titles, headings, crawlability, canonical URLs, accessible content and performance; record baseline and re-test. No ranking guarantee.'],
 workflow: ['AI-assisted enquiry','Map inputs, consent, human handover, permitted message templates and opt-out; prototype with dummy data before any live integration.'],
 design: ['UI/UX and prototyping','Map user tasks; create an interface concept; validate keyboard and mobile flows before deciding development scope.']
};
const stageData={new:'Starting something new',existing:'Improve an existing website',explore:'Explore a prototype first'};
const goalData={clarity:'Clearer customer journey',mobile:'Better mobile usability',enquiries:'More useful enquiry information',search:'Improve search eligibility',operations:'Reduce manual handoff work'};
function buildBrief(type,stage,goal){
 const item=scopeData[type];
 if(!item||!stageData[stage]||!goalData[goal])throw new Error('Invalid selection');
 return ['Kavrix Digital — starter project brief','Project: '+item[0],'Current situation: '+stageData[stage],'Goal: '+goalData[goal],'','Initial scope: '+item[1],'','Please clarify:','• Public website URL, if available','• Intended audience and key page/task','• Content and asset ownership','• Budget range and preferred timeline','• Acceptance criteria and handover expectations','','Draft only. Confirm scope, permissions, cost and release before work starts.'].join('\n');
}
if(typeof module!=='undefined')module.exports={buildBrief,scopeData,stageData,goalData};
if(typeof document!=='undefined'){
 const form=document.querySelector('#planner'),brief=document.querySelector('#brief'),status=document.querySelector('#planner-status'),copy=document.querySelector('#copy');
 form.addEventListener('submit',event=>{event.preventDefault();const data=new FormData(form);brief.value=buildBrief(data.get('type'),data.get('stage'),data.get('goal'));copy.disabled=false;status.textContent='Draft ready. Review and copy it yourself; nothing was submitted.';brief.focus();brief.setSelectionRange(0,0);brief.scrollTop=0});
 copy.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(brief.value);status.textContent='Brief copied.'}catch{brief.focus();brief.select();status.textContent='Clipboard unavailable. Copy the selected text manually.'}});
}
