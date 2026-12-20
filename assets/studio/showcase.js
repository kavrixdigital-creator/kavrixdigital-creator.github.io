// Display sample outcomes. No enquiry data is submitted.
(() => {
  const examples = {
    new: ['“Can I get a quote?”','Review the draft','A new quote request gets a draft reply. A person reviews it before anything goes out.', 'routine'],
    repeat: ['“I sent this twice.”','Check the original','The second request is flagged for review. No new lead or duplicate reply is created.', 'duplicate'],
    urgent: ['“Our AC just failed.”','Alert a person','An urgent repair goes straight to a person. The workflow holds the automatic reply.', 'urgent']
  };
  const board = document.querySelector('.switchboard'), switches = [...board.querySelectorAll('button')];
  const jump = document.querySelector('#demoJump'), base = jump.getAttribute('href');
  for(const button of switches) button.onclick = () => {
    const key = button.dataset.case;
    const [question, route, explanation, scenario] = examples[key];
    switches.forEach(b => b.setAttribute('aria-pressed',String(b===button)));
    board.dataset.active = key;
    board.querySelector('.sampleIn strong').textContent = question;
    board.querySelector('.sampleOut strong').textContent = route;
    document.querySelector('#caseNote').textContent = explanation;
    jump.setAttribute('href',base+'?sample='+scenario);
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches && !document.documentElement.classList.contains('lite')) {
      board.querySelector('.sampleOut').animate?.([{opacity:.6,transform:'translateX(-5px)'},{opacity:1,transform:'none'}],{duration:260});
    }
  };
})();
