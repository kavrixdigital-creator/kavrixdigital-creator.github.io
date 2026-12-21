(()=>{

  // Dependency-free demonstration logic. All contacts below are fictional.
const samples = {
  routine: { id: 'DEMO-001', name: 'Maya Chen (fictional)', service: 'Biweekly home cleaning', area: 'Winter Park', channel: 'Website enquiry', consent: true, urgency: 'routine', missing: ['Pets or access notes'], duplicate: false },
  incomplete: { id: 'DEMO-002', name: 'Alex Rivera (fictional)', service: 'Commercial cleaning', area: '', channel: 'WhatsApp-style enquiry', consent: false, urgency: 'routine', missing: ['Service location', 'Preferred schedule'], duplicate: false },
  duplicate: { id: 'DEMO-001', name: 'Maya Chen (fictional)', service: 'Biweekly home cleaning', area: 'Winter Park', channel: 'Website enquiry', consent: true, urgency: 'routine', missing: [], duplicate: true },
  urgent: { id: 'DEMO-003', name: 'Sam Lee (fictional)', service: 'Urgent HVAC repair', area: 'Orlando', channel: 'Website enquiry', consent: true, urgency: 'urgent', missing: [], duplicate: false }
};

function buildHandoff(request) {
  if (!request || !request.id || !request.service) throw new Error('A request ID and service are required');
  const duplicate = Boolean(request.duplicate);
  const urgent = request.urgency === 'urgent';
  const missing = [...(request.missing || [])];
  const status = duplicate ? 'Review duplicate' : urgent ? 'Urgent human review' : missing.length ? 'Needs details' : 'Ready for staff review';
  const nextAction = duplicate ? 'Compare with the original record; do not create a new lead.' : urgent ? 'Direct to the staffed emergency phone channel. Do not promise an appointment.' : missing.length ? 'Ask staff to review missing details and consent before any follow-up.' : 'Assign an owner to review availability and prepare a quote.';
  const draft = request.consent && !duplicate && !urgent
    ? `Thanks, ${request.name}. We received your ${request.service.toLowerCase()} enquiry${request.area ? ` for ${request.area}` : ''}. A team member will review it and confirm the next step. No appointment or price is confirmed yet.`
    : null;
  return { id: request.id, name: request.name, service: request.service, area: request.area || 'Not provided', channel: request.channel, consent: Boolean(request.consent), status, missing, nextAction, draft, sent: false };
}

  const fields=['id','status','name','channel','service','area','consent','missing','nextAction'];
  const approved=document.querySelector('#approved');
  function render(key){
    const record=buildHandoff(samples[key]);
    for(const field of fields){document.getElementById(field).textContent=field==='consent'?(record.consent?'Yes, in this fictional sample':'No'):field==='missing'?(record.missing.join(', ')||'None'):record[field]}
    document.querySelector('#draft').textContent=record.draft||'No draft prepared. Staff must first review consent, urgency or the duplicate record.';
    approved.checked=false;approved.disabled=!record.draft;
    document.querySelector('#approval').textContent='Nothing is sent from this demo.';
    document.querySelectorAll('[data-sample]').forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.sample===key)));
  }
  document.querySelectorAll('[data-sample]').forEach(button=>button.addEventListener('click',()=>render(button.dataset.sample)));
  approved.addEventListener('change',()=>{document.querySelector('#approval').textContent=approved.checked?'Reviewed for demonstration only. No message was sent.':'Nothing is sent from this demo.'});
  const sample=new URLSearchParams(location.search).get('sample');
  render(Object.prototype.hasOwnProperty.call(samples,sample)?sample:'routine');

})();