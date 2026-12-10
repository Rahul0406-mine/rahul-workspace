JSON.stringify([...document.querySelectorAll('article')].map(a=>{
 const t=a.querySelector('[data-testid="tweetText"]');
 const links=[...a.querySelectorAll('a')].map(x=>x.href).filter(h=>/status|article/.test(h));
 const g=a.querySelector('[role="group"]');
 return {url:links[0]||null,links:links.slice(0,4),text:(t?t.innerText:a.innerText).slice(0,200),metrics:g?g.getAttribute('aria-label'):null,card:(a.querySelector('[data-testid="card.wrapper"]')||{}).innerText||null};
}))
