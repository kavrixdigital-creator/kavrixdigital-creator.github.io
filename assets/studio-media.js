'use strict';
(()=> {
 const videos=[...document.querySelectorAll('video')];
 videos.forEach(v=>v.addEventListener('play',()=>{videos.forEach(other=>{if(other!==v)other.pause()})}));
 document.addEventListener('visibilitychange',()=>{if(document.hidden)videos.forEach(v=>v.pause())});
})();
