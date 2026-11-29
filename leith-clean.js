/* LEITH clean layout: existing localStorage and listeners remain unchanged */
(function(){
  const removed=new Set(['leith-ai','briefing','vision','memory','library']);
  function init(){
    const tasks=document.getElementById('tasks');
    if(!tasks)return;
    for(const [name,title] of [['faith','الدين والأذكار'],['habits','العادات اليومية']]){
      const section=document.getElementById(name);
      if(!section)return;
      section.id='task-'+name;
      section.removeAttribute('data-view');
      section.removeAttribute('aria-hidden');
      section.classList.remove('is-current','reveal');
      section.classList.add('leith-task-subsection');
      const heading=section.querySelector('h2');
      if(heading) heading.textContent=title;
      tasks.appendChild(section);
    }
    const safeRoute=()=>{
      const hash=decodeURIComponent(location.hash.slice(1));
      if(removed.has(hash)){location.replace(location.pathname+location.search+'#ceo');return;}
      if(hash==='faith'||hash==='habits')location.replace(location.pathname+location.search+'#tasks');
    };
    addEventListener('hashchange',safeRoute);safeRoute();
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
