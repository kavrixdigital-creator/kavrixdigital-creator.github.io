'use strict';
const scopeData = {
 motion: ['Video production and motion design','Agree on the audience, script, rights to brand assets, storyboard, sound, aspect ratios, revisions and release approval.'],
 website: ['Website development / WordPress','Agree on key pages, responsive layout, content source, enquiry CTA and browser QA.'],
 store: ['WordPress / WooCommerce','Review catalogue, product details, mobile browsing, cart and enquiry flow; confirm payment and fulfilment separately.'],
 search: ['SEO and digital marketing','Review titles, headings, crawlability, canonical URLs, accessible content and performance; record baseline and re-test. No ranking guarantee.'],
 workflow: ['AI automation and agents','Map inputs, consent, human handover, permitted message templates and opt-out; prototype with dummy data before any live integration.'],
 design: ['Creative design and prototyping','Agree on brand guidelines, formats and design ownership. Review creative concepts and check interface behaviour on mobile.']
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
 const form=document.querySelector('#planner'),brief=document.querySelector('#brief'),statusEl=document.querySelector('#planner-status'),copy=document.querySelector('#copy'),share=document.querySelector('#share');
 const initial=new URLSearchParams(location.search).get('type');
 if(initial && Object.prototype.hasOwnProperty.call(scopeData,initial)) form.elements.type.value=initial;
 function refreshShare(){
   const text=brief.value.trim();
   copy.disabled=share.hidden=!text;
   document.querySelector('#wa').href='https://wa.me/923373946285?text='+encodeURIComponent(text);
   document.querySelector('#mail').href='mailto:kavrixdigital@gmail.com?subject=Project%20enquiry&body='+encodeURIComponent(text);
 }
 form.addEventListener('submit',e=>{
   e.preventDefault();
   const d=new FormData(form);
   brief.value=buildBrief(d.get('type'),d.get('stage'),d.get('goal'));
   refreshShare();
   statusEl.textContent='Draft ready. Edit or copy it here. Sharing links pass the draft to the selected app for review. Nothing has been sent.';
   brief.focus();brief.setSelectionRange(0,0);brief.scrollTop=0;
 });
 form.addEventListener('change',()=>{if(brief.value)statusEl.textContent='Selections changed. Rebuild to replace the current draft.'});
 brief.addEventListener('input',refreshShare);
 copy.addEventListener('click',async()=>{
   try{await navigator.clipboard.writeText(brief.value);statusEl.textContent='Brief copied.'}
   catch{brief.focus();brief.select();statusEl.textContent='Copy the selected text manually.'}
 });
}
